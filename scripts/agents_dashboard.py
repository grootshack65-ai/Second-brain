"""Make the agent control room data from Agents/status/.

Run:  python scripts/agents_dashboard.py
Writes dashboard-data/agents/{agents,runs,issues,reports}.json
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEAM = [
    {"agent": "admin", "name": "Admin", "role": "Checks everything, stores it, pushes to GitHub", "reports_to": "Groot", "order": 1},
    {"agent": "manager", "name": "Manager", "role": "Runs the scouts, fixes problems, writes the daily report", "reports_to": "Admin", "order": 2},
    {"agent": "news", "name": "News scout", "role": "World news via World Monitor and news sites", "reports_to": "Manager", "order": 3},
    {"agent": "github-trends", "name": "GitHub scout", "role": "Repos gaining stars fast, and what they do", "reports_to": "Manager", "order": 4},
    {"agent": "markets", "name": "Markets scout", "role": "Nasdaq, S&P 500, Dow, Nifty, Sensex and more", "reports_to": "Manager", "order": 5},
    {"agent": "weather", "name": "Weather scout", "role": "Weather alerts, earthquakes, storms, floods", "reports_to": "Manager", "order": 6},
    {"agent": "research-lead", "name": "Research lead", "role": "Daily research: picks 50 starter pages, runs 6 research agents, checks and stores them", "reports_to": "Groot", "order": 7},
    {"agent": "research-world", "name": "World researcher", "role": "Fills World Encyclopedia pages (15 a day)", "reports_to": "Research lead", "order": 8},
    {"agent": "research-games", "name": "Games researcher", "role": "Fills games pages (7 a day)", "reports_to": "Research lead", "order": 9},
    {"agent": "research-health", "name": "Health researcher", "role": "Fills health pages (7 a day)", "reports_to": "Research lead", "order": 10},
    {"agent": "research-history", "name": "History researcher", "role": "Fills history pages (7 a day)", "reports_to": "Research lead", "order": 11},
    {"agent": "research-medicine", "name": "Medicine researcher", "role": "Fills medicine pages (7 a day)", "reports_to": "Research lead", "order": 12},
    {"agent": "research-trading", "name": "Trading researcher", "role": "Fills trading pages (7 a day)", "reports_to": "Research lead", "order": 13},
]


def load(path):
    p = ROOT / path
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []


def main():
    runs = sorted(load("Agents/status/runs.json"), key=lambda r: (r["date"], r["agent"]), reverse=True)
    issues = sorted(load("Agents/status/issues.json"), key=lambda r: r["date"], reverse=True)
    agents = []
    for a in TEAM:
        mine = [r for r in runs if r["agent"] == a["agent"]]
        last = mine[0] if mine else None
        agents.append(dict(a,
                           last_run=last["date"] if last else "",
                           status=last["status"] if last else "not run yet",
                           items=last.get("items", 0) if last else 0,
                           runs=len(mine),
                           ok_runs=sum(1 for r in mine if r["status"] == "ok"),
                           problems=sum(1 for i in issues if i["agent"] == a["agent"])))
    reports = []
    for p in sorted((ROOT / "Agents/reports").glob("*.md"), reverse=True):
        text = p.read_text(encoding="utf-8")
        m = re.search(r"## In 30 seconds\n(.*?)(\n## |\Z)", text, re.S)
        bullets = [b.strip("- ").strip() for b in (m.group(1).strip().splitlines() if m else []) if b.strip().startswith("-")]
        reports.append({"date": p.stem, "headline": bullets[0] if bullets else "",
                        "points": len(bullets),
                        "link": f"https://github.com/grootshack65-ai/Second-brain/blob/main/Agents/reports/{p.name}"})
    out = ROOT / "dashboard-data/agents"
    out.mkdir(parents=True, exist_ok=True)
    for name, rows in (("agents", agents), ("runs", runs), ("issues", issues), ("reports", reports)):
        (out / f"{name}.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"{len(agents)} agents, {len(runs)} runs, {len(issues)} issues, {len(reports)} reports")


if __name__ == "__main__":
    main()
