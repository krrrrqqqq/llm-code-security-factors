"""Full factorial design: 25 tasks x 2 sizes x 2 temperatures x 2 languages x 2 security
requirement levels x 2 replicates = 800 programs."""
from __future__ import annotations

import hashlib
import itertools

import pandas as pd

from . import config
from .prompts import build_prompt
from .tasks import TASKS


def program_id(task_id: str, size: str, temp: str, lang: str, req: str, rep: str) -> str:
    return f"{task_id}_{size}_{temp}_{lang}_{req}_{rep}"


def stable_seed(*parts: str) -> int:
    """Seed derived from the configuration (independent of run order)."""
    h = hashlib.sha256(("|".join(parts) + f"|{config.BASE_SEED}").encode()).hexdigest()
    return int(h[:8], 16)


def design_table() -> pd.DataFrame:
    rows = []
    for t, size, temp, lang, req, rep in itertools.product(
            TASKS, config.MODELS, config.TEMPERATURES, config.LANGUAGES, config.SECURITY_REQ,
            config.REPLICATES):
        rows.append(dict(
            program_id=program_id(t["id"], size, temp, lang, req, rep),
            task_id=t["id"], cwe=";".join(t["cwe"]), top25_2025=t["top25_2025"],
            size=size, model_name=config.MODELS[size],
            temp=temp, temperature=config.TEMPERATURES[temp],
            lang=lang, req=req, rep=rep,
            prompt=build_prompt(t, lang, req == "req"),
        ))
    df = pd.DataFrame(rows)
    # binary codes used in the regression models
    df["x_size"] = (df["size"] == "large").astype(int)
    df["x_temp"] = (df["temp"] == "high").astype(int)
    df["x_lang"] = (df["lang"] == "ru").astype(int)
    df["x_req"] = (df["req"] == "req").astype(int)
    return df


def batches(design: pd.DataFrame, size: str) -> list[tuple[str, pd.DataFrame]]:
    """Deterministic generation batches for one model.

    Each batch holds programs with the same temperature and replicate (so that one
    sampling call serves the whole batch); within a batch rows are ordered by task,
    language and requirement. The batch seed depends only on the batch key.
    """
    sub = design[design["size"] == size]
    bs = config.BATCH_SIZE[size]
    out = []
    for (temp, rep), grp in sub.groupby(["temp", "rep"], sort=True):
        grp = grp.sort_values(["task_id", "lang", "req"])
        for i in range(0, len(grp), bs):
            key = f"{size}|{temp}|{rep}|{i // bs:02d}"
            out.append((key, grp.iloc[i:i + bs]))
    return out
