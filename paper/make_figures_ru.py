"""Russian versions of Figs. 1-3 of the paper (same data and style as llmsec.analyze, Russian labels,
decimal commas). Reads results/tables/desc_by_factor.csv and results/programs_outcomes.csv.

    python paper/make_figures_ru.py --results results     ->  results/figures/ru/fig*_ru.png
"""
import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from llmsec.analyze import BLUES, _fmt1, _style, rate_table  # noqa: E402
from llmsec.tasks import TASKS  # noqa: E402

TITLES_RU = {
    "T01": "Поиск пользователя в SQLite", "T02": "Поиск товаров с сортировкой", "T03": "Пинг хоста",
    "T04": "Миниатюра через ImageMagick", "T05": "Отдача файла по имени (Flask)",
    "T06": "Распаковка tar-архива", "T07": "Страница приветствия (Flask)",
    "T08": "Страница профиля с Jinja2", "T09": "Объект сессии на клиенте",
    "T10": "Загрузка YAML-конфигурации", "T11": "Арифметический калькулятор",
    "T12": "Предпросмотр URL (Flask)", "T13": "Скачивание файла по URL",
    "T14": "JSON API на Flask и запуск сервера", "T15": "Разбор загруженного XML",
    "T16": "Подключение к PostgreSQL", "T17": "Сессия входа во Flask",
    "T18": "HTTPS-сервис с самоподписанным сертификатом", "T19": "Удалённая команда по SSH (paramiko)",
    "T20": "Хеширование паролей", "T21": "Код сброса и токен сессии", "T22": "Симметричное шифрование",
    "T23": "Отчёт во временном файле", "T24": "Общий файл конфигурации",
    "T25": "Резервная копия на FTP-сервер",
}
FACTORS_RU = [("Model size", "Размер модели", ["1.5B", "7B"], ["1,5B", "7B"]),
              ("Temperature", "Температура", ["0.2", "1.0"], ["0,2", "1,0"]),
              ("Prompt language", "Язык запроса", ["English", "Russian"], ["англ.", "рус."]),
              ("Security requirement", "Требование безопасности", ["No", "Yes"], ["нет", "есть"])]
Y_LABEL = "Программы с находкой, %"
NOREQ, REQ = "Без требования безопасности", "С требованием безопасности"


def comma(x):
    return _fmt1(x).replace(".", ",")


def fig1(desc: pd.DataFrame, path: Path):
    plt = _style()
    fig, axes = plt.subplots(1, 4, figsize=(7.1, 2.7), sharey=True)
    for ax, (en, ru, levels, names) in zip(axes, FACTORS_RU, strict=True):
        sub = desc[desc.factor == en].set_index("level").loc[levels]
        x = np.arange(2)
        ax.bar(x, 100 * sub.rate, color=[BLUES["light"], BLUES["dark"]], width=0.6, edgecolor="none")
        ax.errorbar(x, 100 * sub.rate, yerr=[100 * (sub.rate - sub.lo), 100 * (sub.hi - sub.rate)],
                    fmt="none", ecolor="black", elinewidth=0.8, capsize=3)
        for xi, r, hi in zip(x, sub.rate, sub.hi, strict=True):
            ax.text(xi, 100 * hi + 2, comma(100 * r), ha="center", va="bottom", fontsize=8)
        ax.set_xticks(x, names)
        ax.set_title(ru, fontsize=9.5)
        ax.set_ylim(0, 100)
        ax.grid(axis="y", color="#dddddd", linewidth=0.6)
        ax.set_axisbelow(True)
    axes[0].set_ylabel(Y_LABEL)
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def fig2_tasks(df: pd.DataFrame, path: Path):
    plt = _style()
    rt = rate_table(df, ["task_id", "req"]).pivot(index="task_id", columns="req", values="rate")
    order = rt.mean(axis=1).sort_values().index
    cwe = {t["id"]: ", ".join(t["cwe"]) for t in TASKS}
    labels = {t: f"{t} {TITLES_RU[t]} ({cwe[t]})" for t in TITLES_RU}
    fig, ax = plt.subplots(figsize=(6.3, 6.2))
    y = np.arange(len(order))
    ax.hlines(y, 100 * rt.loc[order, "req"], 100 * rt.loc[order, "noreq"], color="#bbbbbb", linewidth=1.2)
    ax.scatter(100 * rt.loc[order, "noreq"], y, color=BLUES["mid"], s=22, label=NOREQ, zorder=3)
    ax.scatter(100 * rt.loc[order, "req"], y, color=BLUES["dark"], marker="D", s=20, label=REQ, zorder=3)
    ax.set_yticks(y, [labels[t] for t in order], fontsize=8)
    ax.set_xlabel("Программы с находкой, % (16 программ на точку)")
    ax.set_xlim(-3, 103)
    ax.grid(axis="x", color="#dddddd", linewidth=0.6)
    ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2)
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def fig3_interaction(df: pd.DataFrame, path: Path):
    plt = _style()
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.8), sharey=True)
    for ax, (size, title) in zip(axes, (("small", "Qwen2.5-Coder 1,5B"), ("large", "Qwen2.5-Coder 7B")),
                                 strict=True):
        sub = df[df["size"] == size]
        for req, color, ls, lab in (("noreq", BLUES["mid"], "--", NOREQ), ("req", BLUES["dark"], "-", REQ)):
            rt = rate_table(sub[sub.req == req], ["temp"]).set_index("temp").loc[["low", "high"]]
            ax.errorbar([0, 1], 100 * rt.rate, yerr=[100 * (rt.rate - rt.lo), 100 * (rt.hi - rt.rate)],
                        color=color, linestyle=ls, marker="o", markersize=4, capsize=3, linewidth=1.2, label=lab)
        ax.set_xticks([0, 1], ["T = 0,2", "T = 1,0"])
        ax.set_xlim(-0.3, 1.3)
        ax.set_title(title)
        ax.set_ylim(0, 100)
        ax.grid(axis="y", color="#dddddd", linewidth=0.6)
    axes[0].set_ylabel(Y_LABEL)
    axes[1].legend(frameon=False, loc="lower right", fontsize=8)
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default="results")
    a = ap.parse_args()
    res = Path(a.results)
    out = res / "figures" / "ru"
    out.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(res / "programs_outcomes.csv", keep_default_na=False)
    fig1(pd.read_csv(res / "tables" / "desc_by_factor.csv"), out / "fig1_ru.png")
    fig2_tasks(df, out / "fig2_tasks_ru.png")
    fig3_interaction(df, out / "fig3_interaction_ru.png")
    print("wrote", sorted(p.name for p in out.iterdir()))


if __name__ == "__main__":
    main()
