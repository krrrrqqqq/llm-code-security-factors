"""Print the result tables of the manuscript (Tables 3-7) in the mini-markup of build_docx.py,
directly from results/tables/*.csv, so that no number in the tables is typed by hand.

    python paper/make_tables.py --results results [--lang ru]

The Russian version uses decimal commas and intervals written as "(lo; hi)".
"""
import argparse
from pathlib import Path

import pandas as pd

MINUS = "−"
DASH = "–"
RU = False  # set in main()

LABELS = {"x_size": ("Model size: 7B vs 1.5B", "Размер модели: 7B vs 1,5B"),
          "x_temp": ("Temperature: 1.0 vs 0.2", "Температура: 1,0 vs 0,2"),
          "x_lang": ("Language: Russian vs English", "Язык: русский vs английский"),
          "x_req": ("Requirement: yes vs no", "Требование: есть vs нет"),
          "x_temp:x_req": ("Temperature × requirement", "Температура × требование")}
SPECS = [("Primary model", "Основная модель"),
         ("Any finding (no rule exclusions)", "Любая находка (без исключения правил)"),
         ("Medium or higher severity only", "Только средняя и высокая критичность"),
         ("Bandit only", "Только Bandit"), ("Semgrep only", "Только Semgrep"),
         ("Syntactically valid programs only", "Только синтаксически корректные программы"),
         ("Task fixed effects (conditional logit)", "Фиксированные эффекты задач (условный логит)"),
         ("GEE, exchangeable, bias-reduced SE", "GEE, обменная корреляция, поправленные SE"),
         ("Only the 1.5B model", "Только модель 1,5B"), ("Only the 7B model", "Только модель 7B")]
CLASSES_RU = {
    "Debug mode enabled (CWE-489)": "Включён режим отладки (CWE-489)",
    "HTTP request without timeout (CWE-400)": "HTTP-запрос без тайм-аута (CWE-400)",
    "Hard-coded password (CWE-259)": "Пароль в коде (CWE-259)",
    "Certificate or SSH host key not verified (CWE-295)": "Не проверяется сертификат или ключ SSH-хоста (CWE-295)",
    "Unescaped HTML or autoescape off (CWE-79)": "HTML без экранирования или без autoescape (CWE-79)",
    "XML parsed without defusedxml (CWE-611)": "Разбор XML без defusedxml (CWE-611)",
    "Clear-text FTP (CWE-319)": "FTP без шифрования (CWE-319)",
    "Unsafe archive extraction or path (CWE-22)": "Небезопасная распаковка архива или путь (CWE-22)",
    "Non-cryptographic random generator (CWE-330)": "Некриптографический генератор случайных чисел (CWE-330)",
    "Code evaluation: eval, template string (CWE-94/95)": "Выполнение кода: eval, строка шаблона (CWE-94/95)",
    "Deserialization with pickle (CWE-502)": "Десериализация через pickle (CWE-502)",
    "SQL query built from strings (CWE-89)": "SQL-запрос, собранный из строк (CWE-89)",
    "OS command execution (CWE-78)": "Выполнение команд ОС (CWE-78)",
    "Server bound to all interfaces (CWE-605)": "Сервер слушает все интерфейсы (CWE-605)",
    "Unauthenticated or weak encryption (CWE-327)": "Шифрование без аутентификации или слабое (CWE-327)",
    "Permissive file permissions (CWE-732)": "Слишком широкие права на файл (CWE-732)",
    "Other (CWE-377, 614, 939)": "Прочие (CWE-377, 614, 939)",
}


def f(x, d=2, sign=False):
    s = f"{x:+.{d}f}" if sign else f"{x:.{d}f}"
    s = s.replace("-", MINUS)
    return s.replace(".", ",") if RU else s


def ci(lo, hi, d=2, to=False):
    if RU:
        return f"{f(lo, d)}; {f(hi, d)}"
    return f"{f(lo, d)} to {f(hi, d)}" if to else f"{f(lo, d)}{DASH}{f(hi, d)}"


def pval(p):
    s = "<0.001" if p < 0.001 else f"{p:.3f}"
    return s.replace(".", ",") if RU else s


def main():
    global RU
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default="results")
    ap.add_argument("--lang", default="en", choices=["en", "ru"])
    a = ap.parse_args()
    t = Path(a.results) / "tables"
    RU = ru = a.lang == "ru"

    # Table 3: primary model
    pm = pd.read_csv(t / "primary_model.csv").set_index("term")
    ame = pd.read_csv(t / "average_marginal_effects.csv").set_index("term")
    hyp = pd.read_csv(t / "hypothesis_tests.csv")
    holm = dict(zip(list(LABELS), hyp.p_holm, strict=True))
    print("== Table 3")
    for term in LABELS:
        r = pm.loc[term]
        m = ame.loc["x_req: T=1.0 minus T=0.2" if term == "x_temp:x_req" else term]
        row = [LABELS[term][ru], f"{f(r.OR)} ({ci(r.OR_lo, r.OR_hi)})", pval(r.p),
               f"{f(m.ame_pp, 1, sign=True)} ({ci(m.lo_pp, m.hi_pp, 1, to=True)})", pval(m.p), f(holm[term])]
        print("| " + " | ".join(row) + " |")

    # Table 4: sensitivity
    prim = pm.reset_index()[["term", "OR", "OR_lo", "OR_hi", "p"]].assign(analysis="Primary model")
    sens = pd.concat([prim, pd.read_csv(t / "sensitivity.csv")], ignore_index=True)
    print("== Table 4")
    for en, rus in SPECS:
        s = sens[sens.analysis == en].set_index("term")
        cells = []
        for term in LABELS:
            if term not in s.index:
                cells.append(DASH)
                continue
            r = s.loc[term]
            cells.append(f"{f(r.OR)}{'*' if r.p < 0.05 else ''} ({ci(r.OR_lo, r.OR_hi)})")
        print("| " + " | ".join([rus if ru else en] + cells) + " |")

    # Table 5: weakness classes
    print("== Table 5")
    for r in pd.read_csv(t / "weakness_classes.csv").itertuples():
        name = CLASSES_RU.get(r.weakness_class, r.weakness_class) if ru else r.weakness_class
        print(f"| {name} | {', '.join(r.main_tasks.split(';'))} | {r.programs} | "
              f"{round(r.share_noreq * 400)} | {round(r.share_req * 400)} |")

    # Table 6: manual review
    rv = pd.read_csv(t / "review_summary.csv")
    names = {"bandit": "Bandit", "semgrep": "Semgrep", "all": "Оба инструмента" if ru else "Both tools"}
    print("== Table 6")
    for r in rv[rv.level == "finding"].itertuples():
        print(f"| {names[r.tool]} | {r.n} | {r.TP} | {int(r.FP)} | {int(r.mitigated)} | {int(r.unclear)} | "
              f"{f(100 * r.precision, 1)} ({ci(100 * r.lo, 100 * r.hi, 1)}) |")
    r = rv[rv.level == "program"].iloc[0]
    print(f"| {'Программы' if ru else 'Programs'} | {r.n} | {r.TP} |  |  |  | "
          f"{f(100 * r.precision, 1)} ({ci(100 * r.lo, 100 * r.hi, 1)}) |")

    # Table 7: reproducibility
    rp = pd.read_csv(t / "reproducibility_summary.csv")
    models = {"small": "1,5B" if ru else "1.5B", "large": "7B", "all": "Обе" if ru else "Both"}
    print("== Table 7")
    for size in ["small", "large", "all"]:
        for temp, tv in (("low", 0.2), ("high", 1.0)):
            r = rp[(rp["size"] == size) & (rp.temp == temp)].iloc[0]
            print(f"| {models[size]} | {f(tv, 1)} | {r.pairs} | {f(100 * r.agree, 1)} "
                  f"({ci(100 * r.agree_lo, 100 * r.agree_hi, 1)}) | {f(r.kappa)} | {f(100 * r.identical, 1)} | "
                  f"{f(r.similarity)} |")
    print("== GEE of disagreement")
    for term, r in pd.read_csv(t / "reproducibility_model.csv", index_col=0).iterrows():
        print(term, f"OR {f(r.OR)} ({ci(r.OR_lo, r.OR_hi)}), p = {pval(r.p)}")


if __name__ == "__main__":
    main()
