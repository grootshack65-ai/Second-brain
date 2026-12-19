"""Count how much of the second brain is researched and write progress.json.

Run from the vault folder:  python scripts/progress.py
"""
import json
import pathlib
import re
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
AREAS = {
    "World Topics": "05-Resources/World-Topics",
    "Trading Stocks": "05-Resources/Trading-Stocks",
    "Medicine": "05-Resources/Medicine",
    "Health": "05-Resources/Health",
    "Games": "05-Resources/Games",
    "History": "05-Resources/History",
    "World Encyclopedia": "05-Resources/World-Encyclopedia",
}


def words(text):
    body = text.split("---", 2)[-1] if text.startswith("---") else text
    return len(re.findall(r"\w+", body))


def main():
    areas = []
    sections = []
    total_words = 0
    for name, folder in AREAS.items():
        notes = [p for p in (ROOT / folder).rglob("*.md") if not p.name.startswith("00-")]
        done = 0
        area_words = 0
        per_section = {}
        for p in notes:
            t = p.read_text(encoding="utf-8")
            researched = "status: to-research" not in t
            m = re.search(r"^section: (.+)$", t, re.M)
            sec = m.group(1) if m else "All"
            s = per_section.setdefault(sec, [0, 0])
            s[0] += 1
            if researched:
                done += 1
                s[1] += 1
                area_words += words(t)
        total_words += area_words
        areas.append({"area": name, "total": len(notes), "researched": done, "words": area_words})
        for sec, (tot, dn) in sorted(per_section.items()):
            sections.append({"area": name, "section": sec, "total": tot, "researched": dn})

    personal = [p for f in ("01-Me", "02-Projects", "03-Areas", "04-People")
                for p in (ROOT / f).rglob("*.md")]
    log = (ROOT / "Log/learning-log.md").read_text(encoding="utf-8")
    entries = [l[2:] for l in log.splitlines() if re.match(r"- \d{4}-\d{2}-\d{2} \|", l)]
    log_rows = []
    for e in entries:
        parts = [x.strip() for x in e.split("|")]
        log_rows.append({"date": parts[0], "area": parts[1], "learned": parts[2],
                         "notes": len(re.findall(r"\[\[", parts[3])) if len(parts) > 3 else 0})
    per_day = {}
    for r in log_rows:
        per_day[r["date"]] = per_day.get(r["date"], 0) + 1

    out = {
        "updated": date.today().isoformat(),
        "totals": {
            "topics": sum(a["total"] for a in areas),
            "researched": sum(a["researched"] for a in areas),
            "words": total_words,
            "personal_notes": len(personal),
            "log_entries": len(log_rows),
        },
        "areas": areas,
        "sections": sections,
        "log": log_rows,
        "log_per_day": [{"date": d, "entries": n} for d, n in sorted(per_day.items())],
    }
    (ROOT / "progress.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    # One file per table, for the progress dashboard
    dd = ROOT / "dashboard-data"
    dd.mkdir(exist_ok=True)
    tot = dict(out["totals"], updated=out["updated"])
    for name, rows in (("totals", [tot]), ("areas", areas), ("sections", sections),
                       ("log", log_rows), ("log_per_day", out["log_per_day"])):
        (dd / f"{name}.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print(json.dumps(out["totals"]))


if __name__ == "__main__":
    main()
