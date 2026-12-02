"""Simulation-based power analysis for the 25-task x 2^4 x 2-replicate design (800 programs).

Data are simulated from a logistic model with a random intercept per task and analysed
with the pre-specified primary model (logistic regression, cluster-robust SE by task,
t reference with 24 df). Run before data collection to justify the sample size.

    python scripts/power_simulation.py --reps 1000
"""
import argparse
import itertools
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from llmsec.analyze import FORMULA_RHS, TERMS  # noqa: E402


def simulate(rng, beta, sigma_task, base_logit):
    rows = []
    task_eff = rng.normal(0, sigma_task, 25)
    for t, s, tp, lang, r, _rep in itertools.product(range(25), (0, 1), (0, 1), (0, 1), (0, 1), (0, 1)):
        eta = (base_logit + task_eff[t] + beta["x_size"] * s + beta["x_temp"] * tp + beta["x_lang"] * lang
               + beta["x_req"] * r + beta["x_temp:x_req"] * tp * r)
        rows.append(dict(task_id=f"T{t}", x_size=s, x_temp=tp, x_lang=lang, x_req=r,
                         y=int(rng.random() < 1 / (1 + np.exp(-eta)))))
    return pd.DataFrame(rows)


def power(beta, sigma_task, base_logit, reps, seed=1):
    rng = np.random.default_rng(seed)
    hits = {t: 0 for t in TERMS}
    rate = []
    for _ in range(reps):
        d = simulate(rng, beta, sigma_task, base_logit)
        rate.append(d.y.mean())
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            res = smf.glm(f"y ~ {FORMULA_RHS}", data=d, family=sm.families.Binomial()).fit(
                cov_type="cluster", cov_kwds={"groups": pd.Categorical(d.task_id).codes}, use_t=True)
        for t in TERMS:
            hits[t] += res.pvalues[t] < 0.05
    return {t: hits[t] / reps for t in TERMS}, float(np.mean(rate))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", type=int, default=1000)
    a = ap.parse_args()
    scenarios = []
    for sigma in (1.0, 1.5, 2.0):
        for name, b in (("moderate", dict(x_size=np.log(0.6), x_temp=np.log(1.6), x_lang=np.log(1.6),
                                          x_req=np.log(0.6), **{"x_temp:x_req": np.log(2.0)})),
                        ("small", dict(x_size=np.log(0.75), x_temp=np.log(1.33), x_lang=np.log(1.33),
                                       x_req=np.log(0.75), **{"x_temp:x_req": np.log(1.5)}))):
            pw, rate = power(b, sigma, base_logit=-0.4, reps=a.reps)
            scenarios.append(dict(sigma_task=sigma, effects=name, mean_rate=round(rate, 3),
                                  **{f"power_{t}": round(v, 3) for t, v in pw.items()}))
    out = pd.DataFrame(scenarios)
    print(out.to_string(index=False))
    Path("docs").mkdir(exist_ok=True)
    out.to_csv("docs/power_simulation.csv", index=False)


if __name__ == "__main__":
    main()
