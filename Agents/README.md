---
type: system
updated: 2026-12-19
---

# Agent team

A daily team of AI agents that watches the world and reports to Groot. It runs every morning as a scheduled task.

## Who's who

```
Groot (boss)
 └── Admin agent      - checks everything, stores it, updates dashboards, pushes to GitHub
      └── Manager agent - runs the 4 scouts, checks their work, fixes problems, writes the daily report
           ├── News scout      - world news (World Monitor + news sites)
           ├── GitHub scout    - repos gaining stars fast, and what they do
           ├── Markets scout   - Nasdaq, S&P 500, Dow, Nifty 50, Sensex, movers
           └── Weather scout   - weather alerts, earthquakes, storms, floods
Groot (boss)
 └── Research lead    - daily: picks 50 starter pages, runs 6 researchers side by side, checks and stores
      ├── World researcher (15 pages)   ├── Games researcher (7)
      ├── Health researcher (7)         ├── History researcher (7)
      └── Medicine researcher (7)       └── Trading researcher (7)
```

The control room is updated after every run of any agent, so it is always live.

**Status (19 Dec 2026):** the daily team briefing above is paused, so usage goes to filling the second brain. The only daily brief is from the **GitHub gem hunter** (`github-gems.md`), which reports straight to Groot every day at 4 PM.

## Daily flow
1. **Manager** starts the 4 scouts at the same time. Each follows its file in this folder and writes `Agents/<scout>/YYYY-MM-DD.md`.
2. **Manager** checks each scout's file against `manager.md`. If one failed or is thin, it re-runs that scout once with the problem spelled out, and logs the problem and the fix.
3. **Manager** writes the daily report: `Agents/reports/YYYY-MM-DD.md`.
4. **Admin** sends the report to a separate checker agent that didn't see the work. The checker picks 5 facts and confirms them against sources. Admin fixes or removes anything that's wrong.
5. **Admin** stores everything: run records in `Agents/status/`, new facts into the matching second-brain notes, a line per scout in `Log/learning-log.md`. Then it refreshes the dashboards and the app and pushes to GitHub.

## Files
- `news.md`, `github-trends.md`, `markets.md`, `weather.md` - scout instructions
- `manager.md`, `admin.md` - checklists for the two bosses
- `reports/` - daily reports (newest is the one to read)
- `status/runs.json` - every agent run (date, agent, status, items, problems)
- `status/issues.json` - every problem found and how it was fixed
- `github-trends/stars.json` - star counts by day, used to measure how fast repos grow

## Dashboards
- Agent control room: Claude artifact "Agent control room", slug `c382509a-ee54-421e-ba3a-7d36d3e6b635`
- Second brain progress and the Second brain app: see `CLAUDE.md`
