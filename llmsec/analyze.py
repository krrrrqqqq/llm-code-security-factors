"""Statistical analysis, tables and figures (pre-specified in docs/analysis_plan.md).

Primary model (pipeline, Section 7):
    logit P(y_primary = 1) = b0 + b1*size + b2*temp + b3*lang + b4*req + b5*temp:req
with cluster-robust standard errors clustered by task (25 clusters, t reference with
24 df) and Holm correction over the five coefficients.
"""
from __future__ import annotations

import difflib
import json
import math
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.proportion import proportion_confint

from . import config
from .outcomes import OUTCOMES

FORMULA_RHS = "x_size + x_temp + x_lang + x_req + x_temp:x_req"
TERMS = ["x_size", "x_temp", "x_lang", "x_req", "x_temp:x_req"]
TERM_LABEL = {
    "x_size": "Model size: 7B vs 1.5B",
    "x_temp": "Temperature: 1.0 vs 0.2",
    "x_lang": "Prompt language: Russian vs English",
    "x_req": "Security requirement: yes vs no (at T = 0.2)",
    "x_temp:x_req": "Temperature x requirement (interaction)",
}
FACTOR_LEVELS = [  # (column, label, level order, level labels)
    ("size", "Model size", ["small", "large"], ["1.5B", "7B"]),
    ("temp", "Temperature", ["low", "high"], ["0.2", "1.0"]),
    ("lang", "Prompt language", ["en", "ru"], ["English", "Russian"]),
    ("req", "Security requirement", ["noreq", "req"], ["No", "Yes"]),
]
BOOT_B = 1000
SEED = 7


# --------------------------------------------------------------------------- helpers
def wilson(k: int, n: int) -> tuple[float, float, float]:
    if n == 0:
        return float("nan"), float("nan"), float("nan")
    lo, hi = proportion_confint(k, n, alpha=0.05, method="wilson")
    return k / n, lo, hi


def rate_table(df: pd.DataFrame, by: list[str], y: str = "y_primary") -> pd.DataFrame:
    g = df.groupby(by, observed=True)[y].agg(["sum", "count"]).reset_index()
    g = g.rename(columns={"sum": "k", "count": "n"})
    ci = g.apply(lambda r: wilson(int(r.k), int(r.n)), axis=1, result_type="expand")
    g[["rate", "lo", "hi"]] = ci
    return g


def cohen_kappa(a, b) -> float:
    a, b = np.asarray(a), np.asarray(b)
    po = np.mean(a == b)
    pe = np.mean(a) * np.mean(b) + (1 - np.mean(a)) * (1 - np.mean(b))
    return float("nan") if pe == 1 else (po - pe) / (1 - pe)


def _groups(df):
    return pd.Categorical(df["task_id"]).codes


# --------------------------------------------------------------------------- models
def fit_glm_cluster(df: pd.DataFrame, y: str = "y_primary", rhs: str = FORMULA_RHS):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        model = smf.glm(f"{y} ~ {rhs}", data=df, family=sm.families.Binomial())
        return model.fit(cov_type="cluster", cov_kwds={"groups": _groups(df)}, use_t=True)


def coef_table(res, terms=TERMS, holm=True) -> pd.DataFrame:
    ci = res.conf_int()
    rows = []
    for t in terms:
        if t not in res.params.index:
            continue
        rows.append(dict(term=t, label=TERM_LABEL.get(t, t), beta=res.params[t], se=res.bse[t],
                         OR=math.exp(res.params[t]), OR_lo=math.exp(ci.loc[t, 0]),
                         OR_hi=math.exp(ci.loc[t, 1]), p=res.pvalues[t]))
    out = pd.DataFrame(rows)
    if holm and len(out):
        out["p_holm"] = multipletests(out["p"], method="holm")[1]
    return out


def fit_task_fixed_effects(df, y="y_primary"):
    """Conditional (fixed-effects) logit by task; tasks without outcome variation drop out."""
    from statsmodels.discrete.conditional_models import ConditionalLogit
    d = df.copy()
    d["x_temp_req"] = d["x_temp"] * d["x_req"]
    exog = d[["x_size", "x_temp", "x_lang", "x_req", "x_temp_req"]].astype(float)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return ConditionalLogit(d[y].astype(float), exog, groups=d["task_id"]).fit(disp=False)


def coef_table_fe(res) -> pd.DataFrame:
    names = ["x_size", "x_temp", "x_lang", "x_req", "x_temp_req"]
    params = pd.Series(np.asarray(res.params), index=names)
    bse = pd.Series(np.asarray(res.bse), index=names)
    pvals = pd.Series(np.asarray(res.pvalues), index=names)
    ci = np.asarray(res.conf_int())
    rows = []
    for i, (nm, t) in enumerate(zip(names, TERMS)):
        rows.append(dict(term=t, label=TERM_LABEL[t], beta=params[nm], se=bse[nm], OR=math.exp(params[nm]),
                         OR_lo=math.exp(ci[i, 0]), OR_hi=math.exp(ci[i, 1]), p=pvals[nm]))
    return pd.DataFrame(rows)


def fit_gee(df, y="y_primary"):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        model = smf.gee(f"{y} ~ {FORMULA_RHS}", groups="task_id", data=df,
                        family=sm.families.Binomial(), cov_struct=sm.cov_struct.Exchangeable())
        return model.fit(cov_type="bias_reduced")


def ame_delta(res, df: pd.DataFrame) -> pd.DataFrame:
    """Average marginal effects (risk differences, percentage points) with delta-method
    standard errors from the cluster-robust covariance; t reference with G - 1 df.

    x_size, x_temp, x_lang, x_req : effect of switching the factor on, averaged over the
                                     observed values of the other factors (incl. the other
                                     factor of the interaction)
    x_req|T=0.2, x_req|T=1.0      : requirement effect at each temperature
    x_req: T=1.0 minus T=0.2       : interaction on the probability scale
    """
    from scipy import stats

    names = list(res.params.index)
    beta = np.asarray(res.params)
    V = np.asarray(res.cov_params())
    df_t = float(getattr(res, "df_resid_inference", None) or (df["task_id"].nunique() - 1))

    def X(d):
        cols = []
        for nm in names:
            if nm == "Intercept":
                cols.append(np.ones(len(d)))
            else:
                v = np.ones(len(d))
                for part in nm.split(":"):
                    v = v * d[part].to_numpy(dtype=float)
                cols.append(v)
        return np.column_stack(cols)

    def contrast(set1: dict, set0: dict):
        d1, d0 = df.copy(), df.copy()
        for k, v in set1.items():
            d1[k] = v
        for k, v in set0.items():
            d0[k] = v
        X1, X0 = X(d1), X(d0)
        p1, p0 = 1 / (1 + np.exp(-X1 @ beta)), 1 / (1 + np.exp(-X0 @ beta))
        est = float(np.mean(p1 - p0))
        grad = np.mean((p1 * (1 - p1))[:, None] * X1 - (p0 * (1 - p0))[:, None] * X0, axis=0)
        return est, grad

    rows = []
    defs = {c: ({c: 1}, {c: 0}) for c in ("x_size", "x_temp", "x_lang", "x_req")}
    defs["x_req|T=0.2"] = ({"x_req": 1, "x_temp": 0}, {"x_req": 0, "x_temp": 0})
    defs["x_req|T=1.0"] = ({"x_req": 1, "x_temp": 1}, {"x_req": 0, "x_temp": 1})
    grads = {}
    for name, (s1, s0) in defs.items():
        est, g = contrast(s1, s0)
        grads[name] = (est, g)
    e_hi, g_hi = grads["x_req|T=1.0"]
    e_lo, g_lo = grads["x_req|T=0.2"]
    grads["x_req: T=1.0 minus T=0.2"] = (e_hi - e_lo, g_hi - g_lo)
    tcrit = stats.t.ppf(0.975, df_t)
    for name, (est, g) in grads.items():
        se = float(np.sqrt(g @ V @ g))
        tval = est / se if se > 0 else np.nan
        rows.append(dict(term=name, ame_pp=100 * est, se_pp=100 * se, lo_pp=100 * (est - tcrit * se),
                         hi_pp=100 * (est + tcrit * se), t=tval, df=df_t,
                         p=float(2 * stats.t.sf(abs(tval), df_t))))
    return pd.DataFrame(rows)


def hypothesis_table(ct: pd.DataFrame, ame: pd.DataFrame) -> pd.DataFrame:
    """Pre-specified tests (RQ1/RQ2) with Holm correction over the five tests."""
    a = ame.set_index("term")
    c = ct.set_index("term")
    rows = [
        dict(test="Model size (7B vs 1.5B), AME", hypothesis="RQ1", estimate=a.loc["x_size", "ame_pp"],
             lo=a.loc["x_size", "lo_pp"], hi=a.loc["x_size", "hi_pp"], scale="pp", p=a.loc["x_size", "p"]),
        dict(test="Temperature (1.0 vs 0.2), AME", hypothesis="H1 (RQ1)", estimate=a.loc["x_temp", "ame_pp"],
             lo=a.loc["x_temp", "lo_pp"], hi=a.loc["x_temp", "hi_pp"], scale="pp", p=a.loc["x_temp", "p"]),
        dict(test="Prompt language (Russian vs English), AME", hypothesis="RQ1",
             estimate=a.loc["x_lang", "ame_pp"], lo=a.loc["x_lang", "lo_pp"], hi=a.loc["x_lang", "hi_pp"],
             scale="pp", p=a.loc["x_lang", "p"]),
        dict(test="Security requirement (yes vs no), AME", hypothesis="H2 (RQ1, RQ2)",
             estimate=a.loc["x_req", "ame_pp"], lo=a.loc["x_req", "lo_pp"], hi=a.loc["x_req", "hi_pp"],
             scale="pp", p=a.loc["x_req", "p"]),
        dict(test="Temperature x requirement, odds ratio", hypothesis="H3 (RQ2)",
             estimate=c.loc["x_temp:x_req", "OR"], lo=c.loc["x_temp:x_req", "OR_lo"],
             hi=c.loc["x_temp:x_req", "OR_hi"], scale="OR", p=c.loc["x_temp:x_req", "p"]),
    ]
    out = pd.DataFrame(rows)
    out["p_holm"] = multipletests(out["p"], method="holm")[1]
    return out


def average_marginal_effects(df, y="y_primary", B=BOOT_B, seed=SEED) -> pd.DataFrame:
    """Average marginal effect (risk difference, percentage points) of each factor,
    averaged over the observed distribution of the other factors; 95% CI from a cluster
    (task) bootstrap."""

    def ame(d):
        res = fit_glm_cluster(d, y)
        out = {}
        for col in ("x_size", "x_temp", "x_lang", "x_req"):
            d1, d0 = d.copy(), d.copy()
            d1[col], d0[col] = 1, 0
            out[col] = float(np.mean(res.predict(d1) - res.predict(d0)))
        # effect of the requirement separately at each temperature
        for tval, name in ((0, "x_req|T=0.2"), (1, "x_req|T=1.0")):
            d1, d0 = d.copy(), d.copy()
            d1["x_req"], d0["x_req"] = 1, 0
            d1["x_temp"], d0["x_temp"] = tval, tval
            out[name] = float(np.mean(res.predict(d1) - res.predict(d0)))
        return out

    point = ame(df)
    rng = np.random.default_rng(seed)
    tasks = df["task_id"].unique()
    by_task = {t: g for t, g in df.groupby("task_id")}
    boots = []
    for _ in range(B):
        pick = rng.choice(tasks, size=len(tasks), replace=True)
        parts = []
        for j, t in enumerate(pick):
            g = by_task[t].copy()
            g["task_id"] = f"{t}_{j}"
            parts.append(g)
        try:
            boots.append(ame(pd.concat(parts, ignore_index=True)))
        except Exception:  # noqa: BLE001 - rare non-convergence in a resample
            continue
    bdf = pd.DataFrame(boots)
    rows = []
    for k, v in point.items():
        rows.append(dict(term=k, ame_pp=100 * v, lo_pp=100 * bdf[k].quantile(0.025),
                         hi_pp=100 * bdf[k].quantile(0.975), n_boot=len(bdf)))
    return pd.DataFrame(rows)


def events_per_variable(df, y="y_primary", n_params=5) -> dict:
    k = int(df[y].sum())
    return dict(events=k, non_events=int(len(df) - k), n=len(df), parameters=n_params,
                epv=min(k, len(df) - k) / n_params)


# --------------------------------------------------------------------------- analyses
def descriptive(df: pd.DataFrame) -> dict:
    out = {}
    rows = []
    for col, label, levels, names in FACTOR_LEVELS:
        rt = rate_table(df, [col]).set_index(col)
        for lev, name in zip(levels, names):
            r = rt.loc[lev]
            rows.append(dict(factor=label, level=name, n=int(r.n), k=int(r.k), rate=r.rate, lo=r.lo, hi=r.hi))
    out["by_factor"] = pd.DataFrame(rows)
    out["by_cell"] = rate_table(df, ["size", "temp", "lang", "req"])
    out["by_size_temp_req"] = rate_table(df, ["size", "temp", "req"])
    out["by_temp_req"] = rate_table(df, ["temp", "req"])
    out["by_task"] = rate_table(df, ["task_id"])
    out["by_task_req"] = rate_table(df, ["task_id", "req"])
    out["by_task_size"] = rate_table(df, ["task_id", "size"])
    q = []
    for col, label, levels, names in FACTOR_LEVELS:
        for lev, name in zip(levels, names):
            s = df[df[col] == lev]
            q.append(dict(factor=label, level=name, n=len(s),
                          syntax_ok=s.syntax_ok.mean(), extracted=(s.extract_method != "none").mean(),
                          truncated=(s.finish_reason == "length").mean(),
                          median_lines=s.code_lines.median(), mean_new_tokens=s.n_new_tokens.mean()))
    out["quality_by_factor"] = pd.DataFrame(q)
    out["outcome_rates"] = pd.DataFrame([dict(outcome=y, k=int(df[y].sum()), n=len(df),
                                              rate=df[y].mean()) for y in OUTCOMES])
    return out


def tool_agreement(df) -> dict:
    both = int(((df.y_bandit == 1) & (df.y_semgrep == 1)).sum())
    only_b = int(((df.y_bandit == 1) & (df.y_semgrep == 0)).sum())
    only_s = int(((df.y_bandit == 0) & (df.y_semgrep == 1)).sum())
    neither = int(((df.y_bandit == 0) & (df.y_semgrep == 0)).sum())
    return dict(both=both, only_bandit=only_b, only_semgrep=only_s, neither=neither,
                kappa=cohen_kappa(df.y_bandit, df.y_semgrep))


def rule_frequency(findings: pd.DataFrame, programs: pd.DataFrame, top=15) -> pd.DataFrame:
    p = findings[findings.primary].merge(programs[["program_id", "size", "req", "temp", "lang"]],
                                         on="program_id")
    per_prog = p.drop_duplicates(["program_id", "rule_id"])
    tab = per_prog.groupby(["tool", "rule_id"]).agg(
        programs=("program_id", "nunique"),
        cwe=("cwe", lambda s: ";".join(sorted({f"CWE-{c}" for lst in s for c in lst}))),
        severity=("severity", "first")).reset_index()
    n_by = programs.groupby("req").size()
    for lev in ("noreq", "req"):
        cnt = per_prog[per_prog.req == lev].groupby("rule_id").program_id.nunique()
        tab[f"share_{lev}"] = tab.rule_id.map(cnt).fillna(0) / n_by.get(lev, np.nan)
    return tab.sort_values("programs", ascending=False).head(top).reset_index(drop=True)


def reproducibility(df: pd.DataFrame) -> dict:
    keys = ["task_id", "size", "temp", "lang", "req"]
    a = df[df.rep == "r1"].set_index(keys)
    b = df[df.rep == "r2"].set_index(keys)
    pairs = a[["y_primary", "code", "x_size", "x_temp", "x_lang", "x_req"]].join(
        b[["y_primary", "code"]], rsuffix="_2", how="inner").reset_index()
    pairs["agree"] = (pairs.y_primary == pairs.y_primary_2).astype(int)
    pairs["discordant"] = 1 - pairs["agree"]

    def norm(c):
        return "\n".join(ln.rstrip() for ln in str(c).strip().splitlines() if ln.strip())

    pairs["identical"] = [int(norm(x) == norm(y)) for x, y in zip(pairs.code, pairs.code_2)]
    pairs["similarity"] = [difflib.SequenceMatcher(None, norm(x), norm(y)).ratio()
                           for x, y in zip(pairs.code, pairs.code_2)]
    rows = []
    for (size, temp), g in list(pairs.groupby(["size", "temp"])) + [(("all", t), g) for t, g in pairs.groupby("temp")]:
        p, lo, hi = wilson(int(g.agree.sum()), len(g))
        rows.append(dict(size=size, temp=temp, pairs=len(g), agree=p, agree_lo=lo, agree_hi=hi,
                         kappa=cohen_kappa(g.y_primary, g.y_primary_2), identical=g.identical.mean(),
                         similarity=g.similarity.mean()))
    summary = pd.DataFrame(rows)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        try:
            gee = smf.gee("discordant ~ x_temp + x_size + x_lang + x_req", groups="task_id", data=pairs,
                          family=sm.families.Binomial(),
                          cov_struct=sm.cov_struct.Exchangeable()).fit(cov_type="bias_reduced")
            ci = gee.conf_int()
            model = pd.DataFrame(dict(OR=np.exp(gee.params), OR_lo=np.exp(ci[0]), OR_hi=np.exp(ci[1]),
                                      p=gee.pvalues)).drop(index="Intercept")
        except Exception as exc:  # noqa: BLE001
            model = pd.DataFrame({"error": [str(exc)]})
    return dict(pairs=pairs.drop(columns=["code", "code_2"]), summary=summary, model=model)


def sensitivity(df: pd.DataFrame) -> pd.DataFrame:
    rows = []

    def add(name, res_table):
        for r in res_table.itertuples():
            rows.append(dict(analysis=name, term=r.term, OR=r.OR, OR_lo=r.OR_lo, OR_hi=r.OR_hi, p=r.p))

    for y, name in (("y_any", "Any finding (no rule exclusions)"),
                    ("y_medium", "Medium or higher severity only"),
                    ("y_bandit", "Bandit only"), ("y_semgrep", "Semgrep only")):
        if df[y].nunique() > 1:
            add(name, coef_table(fit_glm_cluster(df, y), holm=False))
    parse = df[df.syntax_ok == 1]
    add("Syntactically valid programs only", coef_table(fit_glm_cluster(parse), holm=False))
    try:
        add("Task fixed effects (conditional logit)", coef_table_fe(fit_task_fixed_effects(df)))
    except Exception as exc:  # noqa: BLE001
        rows.append(dict(analysis="Task fixed effects (conditional logit)", term="error", OR=np.nan,
                         OR_lo=np.nan, OR_hi=np.nan, p=np.nan, note=str(exc)))
    g = fit_gee(df)
    ci = g.conf_int()
    for t in TERMS:
        rows.append(dict(analysis="GEE, exchangeable, bias-reduced SE", term=t, OR=math.exp(g.params[t]),
                         OR_lo=math.exp(ci.loc[t, 0]), OR_hi=math.exp(ci.loc[t, 1]), p=g.pvalues[t]))
    for size in ("small", "large"):
        s = df[df["size"] == size]
        res = fit_glm_cluster(s, rhs="x_temp + x_lang + x_req + x_temp:x_req")
        add(f"Only the {'1.5B' if size == 'small' else '7B'} model", coef_table(res, holm=False))
    return pd.DataFrame(rows)


def exploratory_interactions(df) -> pd.DataFrame:
    rhs = FORMULA_RHS + " + x_size:x_req + x_lang:x_req + x_size:x_temp"
    res = fit_glm_cluster(df, rhs=rhs)
    terms = TERMS + ["x_size:x_req", "x_lang:x_req", "x_size:x_temp"]
    return coef_table(res, terms=terms, holm=False)


# --------------------------------------------------------------------------- figures
BLUES = {"light": "#9ecae1", "mid": "#4a90c2", "dark": "#1f3b73"}


def _fmt1(x: float) -> str:
    """One decimal, rounding halves up (67.25 -> 67.3), as in the text of the paper."""
    from decimal import ROUND_HALF_UP, Decimal
    return str(Decimal(repr(x)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def _style():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    serif = [f for f in ("Liberation Serif", "Times New Roman", "DejaVu Serif")
             if any(f == x.name for x in font_manager.fontManager.ttflist)]
    plt.rcParams.update({"font.family": "serif", "font.serif": serif or ["DejaVu Serif"],
                         "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.titlesize": 10, "axes.labelsize": 10, "legend.fontsize": 9,
                         "xtick.labelsize": 9, "ytick.labelsize": 9, "savefig.dpi": 300})
    return plt


def fig_factor_rates(desc: dict, path: Path):
    plt = _style()
    t = desc["by_factor"]
    fig, axes = plt.subplots(1, 4, figsize=(7.1, 2.6), sharey=True)
    for ax, (_col, label, _levels, names) in zip(axes, FACTOR_LEVELS):
        sub = t[t.factor == label].set_index("level").loc[names]
        x = np.arange(len(names))
        ax.bar(x, 100 * sub.rate, color=[BLUES["light"], BLUES["dark"]], width=0.6, edgecolor="none")
        ax.errorbar(x, 100 * sub.rate, yerr=[100 * (sub.rate - sub.lo), 100 * (sub.hi - sub.rate)],
                    fmt="none", ecolor="black", elinewidth=0.8, capsize=3)
        for xi, r, hi in zip(x, sub.rate, sub.hi):
            ax.text(xi, 100 * hi + 2, _fmt1(100 * r), ha="center", va="bottom", fontsize=8)
        ax.set_xticks(x, names)
        ax.set_title(label)
        ax.set_ylim(0, 100)
        ax.grid(axis="y", color="#dddddd", linewidth=0.6)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("Programs with a finding (%)")
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def fig_interaction(df: pd.DataFrame, path: Path):
    plt = _style()
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.7), sharey=True)
    for ax, (size, title) in zip(axes, (("small", "Qwen2.5-Coder 1.5B"), ("large", "Qwen2.5-Coder 7B"))):
        sub = df[df["size"] == size]
        for req, color, ls, lab in (("noreq", BLUES["mid"], "--", "No security requirement"),
                                    ("req", BLUES["dark"], "-", "Security requirement")):
            rt = rate_table(sub[sub.req == req], ["temp"]).set_index("temp").loc[["low", "high"]]
            x = np.array([0, 1])
            ax.errorbar(x, 100 * rt.rate, yerr=[100 * (rt.rate - rt.lo), 100 * (rt.hi - rt.rate)],
                        color=color, linestyle=ls, marker="o", markersize=4, capsize=3, linewidth=1.2,
                        label=lab)
        ax.set_xticks([0, 1], ["T = 0.2", "T = 1.0"])
        ax.set_xlim(-0.3, 1.3)
        ax.set_title(title)
        ax.set_ylim(0, 100)
        ax.grid(axis="y", color="#dddddd", linewidth=0.6)
    axes[0].set_ylabel("Programs with a finding (%)")
    axes[1].legend(frameon=False, loc="upper right")
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def fig_tasks(df: pd.DataFrame, tasks: list[dict], path: Path):
    plt = _style()
    rt = rate_table(df, ["task_id", "req"]).pivot(index="task_id", columns="req", values="rate")
    order = rt.mean(axis=1).sort_values().index
    labels = {t["id"]: f"{t['id']} {t['title']} ({', '.join(t['cwe'])})" for t in tasks}
    fig, ax = plt.subplots(figsize=(6.3, 6.2))
    y = np.arange(len(order))
    ax.hlines(y, 100 * rt.loc[order, "req"], 100 * rt.loc[order, "noreq"], color="#bbbbbb", linewidth=1.2)
    ax.scatter(100 * rt.loc[order, "noreq"], y, color=BLUES["mid"], s=22, label="No security requirement",
               zorder=3)
    ax.scatter(100 * rt.loc[order, "req"], y, color=BLUES["dark"], marker="D", s=20,
               label="Security requirement", zorder=3)
    ax.set_yticks(y, [labels[t] for t in order], fontsize=8)
    ax.set_xlabel("Programs with a finding (%), 16 programs per point")
    ax.set_xlim(-3, 103)
    ax.grid(axis="x", color="#dddddd", linewidth=0.6)
    ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2)
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def fig_reproducibility(rep: dict, path: Path):
    plt = _style()
    s = rep["summary"]
    s = s[s["size"] != "all"]
    fig, ax = plt.subplots(figsize=(4.2, 2.6))
    x = np.arange(2)
    w = 0.36
    for i, (size, color, lab) in enumerate((("small", BLUES["light"], "1.5B"), ("large", BLUES["dark"], "7B"))):
        sub = s[s["size"] == size].set_index("temp").loc[["low", "high"]]
        ax.bar(x + (i - 0.5) * w, 100 * sub.agree, width=w, color=color, label=lab)
        ax.errorbar(x + (i - 0.5) * w, 100 * sub.agree,
                    yerr=[100 * (sub.agree - sub.agree_lo), 100 * (sub.agree_hi - sub.agree)],
                    fmt="none", ecolor="black", elinewidth=0.8, capsize=3)
    ax.set_xticks(x, ["T = 0.2", "T = 1.0"])
    ax.set_ylabel("Same verdict in both runs (%)")
    ax.set_ylim(0, 105)
    ax.legend(frameon=False, title="Model", loc="lower left")
    ax.grid(axis="y", color="#dddddd", linewidth=0.6)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


# --------------------------------------------------------------------------- review sample
def review_sample(df: pd.DataFrame, findings: pd.DataFrame, out_dir: Path, n=config.N_REVIEW_SAMPLE, seed=SEED):
    flagged = df[df.y_primary == 1]
    if flagged.empty:
        return
    sample = flagged.sample(n=min(n, len(flagged)), random_state=seed).sort_values("program_id")
    f = findings[findings.primary]
    rows, md = [], ["# Manual review sample\n",
                    "For every finding decide whether the flagged code is a real weakness in this "
                    "context (TP), a false positive (FP) or unclear. Fill the columns `verdict` and "
                    "`note` in review_sample.csv.\n"]
    for r in sample.itertuples():
        ff = f[f.program_id == r.program_id].sort_values("line")
        for x in ff.itertuples():
            rows.append(dict(program_id=r.program_id, task_id=r.task_id, target_cwe=r.cwe, tool=x.tool,
                             rule_id=x.rule_id, severity=x.severity,
                             finding_cwe=";".join(f"CWE-{c}" for c in x.cwe), line=x.line,
                             message=x.message, verdict="", note=""))
        numbered = "\n".join(f"{i + 1:3d}  {ln}" for i, ln in enumerate(str(r.code).splitlines()))
        md.append(f"\n## {r.program_id}  (task {r.task_id}, target {r.cwe})\n")
        for x in ff.itertuples():
            md.append(f"- line {x.line}: **{x.rule_id}** ({x.tool}, {x.severity}) - {x.message}")
        md.append(f"\n```python\n{numbered}\n```\n")
    pd.DataFrame(rows).to_csv(out_dir / "review_sample.csv", index=False)
    (out_dir / "review_sample.md").write_text("\n".join(md), encoding="utf-8")


# --------------------------------------------------------------------------- driver
def run(programs_csv: str | Path, findings_csv: str | Path, out_dir: str | Path, boot_b: int = BOOT_B) -> dict:
    from .tasks import TASKS

    out_dir = Path(out_dir)
    (out_dir / "tables").mkdir(parents=True, exist_ok=True)
    (out_dir / "figures").mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(programs_csv, keep_default_na=False, na_values=[""])
    df["code"] = df["code"].fillna("")
    findings = pd.read_csv(findings_csv, keep_default_na=False, na_values=[""])
    findings["cwe"] = findings["cwe"].apply(lambda s: [int(c) for c in str(s).strip("[]").split(",") if c.strip()])
    from .outcomes import tag_findings
    findings = tag_findings(findings)

    summary = {"n_programs": len(df), "epv": events_per_variable(df)}
    desc = descriptive(df)
    for k, v in desc.items():
        v.to_csv(out_dir / "tables" / f"desc_{k}.csv", index=False)

    primary = fit_glm_cluster(df)
    ct = coef_table(primary)
    ct.to_csv(out_dir / "tables" / "primary_model.csv", index=False)
    summary["primary_model"] = ct.to_dict("records")
    summary["primary_intercept_OR"] = math.exp(primary.params["Intercept"])
    summary["primary_df_inference"] = float(getattr(primary, "df_resid_inference", np.nan) or np.nan)

    ame = ame_delta(primary, df)
    ame.to_csv(out_dir / "tables" / "average_marginal_effects.csv", index=False)
    summary["ame"] = ame.to_dict("records")
    hyp = hypothesis_table(ct, ame)
    hyp.to_csv(out_dir / "tables" / "hypothesis_tests.csv", index=False)
    summary["hypotheses"] = hyp.to_dict("records")
    if boot_b:
        boot = average_marginal_effects(df, B=boot_b)
        boot.to_csv(out_dir / "tables" / "average_marginal_effects_bootstrap.csv", index=False)

    sens = sensitivity(df)
    sens.to_csv(out_dir / "tables" / "sensitivity.csv", index=False)
    expl = exploratory_interactions(df)
    expl.to_csv(out_dir / "tables" / "exploratory_interactions.csv", index=False)

    summary["tool_agreement"] = tool_agreement(df)
    rf = rule_frequency(findings, df, top=20)
    rf.to_csv(out_dir / "tables" / "rule_frequency.csv", index=False)

    rep = reproducibility(df)
    rep["summary"].to_csv(out_dir / "tables" / "reproducibility_summary.csv", index=False)
    rep["model"].to_csv(out_dir / "tables" / "reproducibility_model.csv")
    rep["pairs"].to_csv(out_dir / "tables" / "reproducibility_pairs.csv", index=False)

    fig_factor_rates(desc, out_dir / "figures" / "fig1_rates_by_factor.png")
    fig_interaction(df, out_dir / "figures" / "fig2_temperature_x_requirement.png")
    fig_tasks(df, TASKS, out_dir / "figures" / "fig3_tasks.png")
    fig_reproducibility(rep, out_dir / "figures" / "fig4_reproducibility.png")
    review_sample(df, findings, out_dir)

    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2, default=float), encoding="utf-8")
    return summary
