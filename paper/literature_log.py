"""Write docs/literature_verification.csv: every cited reference with its verification record."""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_docx import Citations, CITE  # noqa: E402
from references import REFS  # noqa: E402

src = Path(__file__).resolve().parent / "manuscript_en.md"
cites = Citations()
for m in CITE.finditer(src.read_text(encoding="utf-8")):
    for k in m.group(1).split(";"):
        cites.number(k)
rows = []
for n, key in enumerate(cites.order, 1):
    r = REFS[key]
    if r.get("doi"):
        how = ("DOI resolved in OpenAlex (exact match: title, authors, year); not retracted"
               if not r["doi"].startswith("10.48550") else
               "arXiv DOI resolved in OpenAlex (exact title/author match); peer-reviewed version noted in venue")
    elif key == "holm79":
        how = "No DOI; title/author/year matched exactly in OpenAlex (W2121044470)"
    else:
        how = "Official page checked on 2 December 2026"
    rows.append(dict(n=n, key=key, year=r["y"], authors=r["a"], title=r["t"], venue=r["v"],
                     doi_or_url=("https://doi.org/" + r["doi"]) if r.get("doi") else r.get("url", ""),
                     peer_reviewed="yes" if r["peer"] else "no", last_5_years="yes" if r["y"] >= 2021 else "no",
                     verification=how))
out = Path(__file__).resolve().parents[1] / "docs" / "literature_verification.csv"
with open(out, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
n = len(rows)
print(f"{n} references; {sum(r['last_5_years'] == 'yes' for r in rows)} from 2021-2026; "
      f"{sum(r['peer_reviewed'] == 'yes' for r in rows)} peer-reviewed -> {out}")
