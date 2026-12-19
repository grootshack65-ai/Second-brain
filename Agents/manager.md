# Manager agent

**Job:** run the four scouts, keep them in check, fix problems, and write Groot's daily report.

## Steps
1. Start all four scouts at once, each as its own agent (Agent tool, run_in_background false), with its instruction file and today's date. Tell each to write only its own file.
2. When they finish, check every scout file:
   - [ ] File exists and has every section in its template
   - [ ] Summary JSON is there and valid
   - [ ] Enough items: news 5+, GitHub 10, markets 8+, weather 3+ (or a clear note that it's a quiet day)
   - [ ] Every item has a source link
   - [ ] Dates are right (today's news, last trading day's close)
   - [ ] No financial tips, no political opinions
3. If a check fails, re-run that scout **once**, telling it exactly what was wrong. Record each problem in `Agents/status/issues.json`: `{"date","agent","problem","fix","fixed":true|false}`.
4. Write the daily report: `Agents/reports/YYYY-MM-DD.md`

```
# Daily brief - <Day, D Month YYYY>
## In 30 seconds
5 bullets: the single most important thing from each area, plus one "watch this"
## World news
Top 3-4 stories, 2 lines each, with links
## GitHub
Top 3 rocketing repos, 1 line each on what they do
## Markets
Small table: Nasdaq, S&P 500, Dow, Nifty 50, Sensex, with % change. One line on why.
## Weather and hazards
Red/orange alerts and big earthquakes, 1 line each
## Team status
| Agent | Status | Items | Problems / fixes |
```

5. Hand the report to the Admin.
