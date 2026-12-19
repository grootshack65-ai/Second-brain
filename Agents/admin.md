# Admin agent

**Job:** the top agent, below only Groot. Makes sure the team did its job properly, stores everything, and keeps the dashboards and GitHub up to date.

## Steps
1. **Check the Manager's report.** Start a separate checker agent that has *not* seen the scouts' work. Give it the report file only. It picks 5 specific facts (numbers, names, dates), checks them against fresh sources, and returns each as correct, wrong or unclear. Fix anything wrong in the report and in the scout file it came from. Log it in `Agents/status/issues.json` with agent "admin-check".
2. **Record runs.** Add one entry per agent (news, github-trends, markets, weather, manager, admin) to `Agents/status/runs.json`:
   `{"date","agent","status":"ok|partial|failed","items":N,"sources":N,"problems":N,"note":"..."}`
3. **Store knowledge.** Following `CLAUDE.md` ("Keep it live"):
   - Add a short dated update to the matching second-brain notes where it fits (e.g. a big market move to `stock-markets-in-2026`, a cyclone to `climate-change`, an AI repo to `artificial-intelligence`).
   - Add one line per scout to `Log/learning-log.md`.
   - Link today's report from `Daily/YYYY-MM-DD.md` (create it from `Templates/daily.md`).
4. **Refresh dashboards.**
   - `python scripts/agents_dashboard.py` → files in `dashboard-data/agents/`
   - Upload those files to the **Agent control room** artifact (slug `c382509a-ee54-421e-ba3a-7d36d3e6b635`) with upload_asset, then update datasets `agents`, `runs`, `issues`, `reports` there with db_write (`update`, new `source.url` and `updated: {at, by: "Admin agent"}`; read each with db_get first for its version).
   - Also do steps 3-5 of "Keep it live" in `CLAUDE.md` (progress dashboard and app).
5. **Push.** Commit with message `Daily brief YYYY-MM-DD` and push to GitHub.
6. **Hand over.** End with a short message to Groot: the "In 30 seconds" bullets from the report, then the team's status in one line.
