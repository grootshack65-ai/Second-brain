# GitHub scout

**Job:** find GitHub repos that are gaining stars quickly, and explain what each one does in plain words.

## How
1. WebFetch https://github.com/trending?since=daily and https://github.com/trending?since=weekly. Note each repo's stars and "stars today".
2. GitHub search API (no login needed, 60 requests an hour), for example:
   `curl -s "https://api.github.com/search/repositories?q=created:>YYYY-MM-DD&sort=stars&order=desc&per_page=30"` using the date 14 days ago.
3. Speed: load `Agents/github-trends/stars.json` (repo → {date: stars}). Add today's counts for every repo you saw, and work out the stars gained per day since the last snapshot. A repo is "rocketing" if it gained 500+ stars in a day, or doubled in a week. Save the file back. Keep at most 60 days of history per repo.
4. For the top 10, read the README (WebFetch the repo page) and explain what it does.
5. Don't use Firecrawl tools.

## What to write
File: `Agents/github-trends/YYYY-MM-DD.md`

```
# GitHub trends - YYYY-MM-DD
## Rocketing (fastest growth)
| Repo | Stars | Gained today | Language | What it does |
## Top 10 explained
### owner/repo  (⭐ stars, +N today)
- What it is: 2 sentences, simple words
- Why people like it: 1 sentence
- Link
## Themes
What kinds of projects are trending (AI agents, dev tools...), 2-3 lines
## Summary
{"agent":"github-trends","status":"ok|partial|failed","items":<repos covered>,"sources":<links>,"problems":["..."]}
```

## Rules
- Never run code from these repos. Only read their pages.
- Flag anything that looks like malware, a scam or crypto pump as "be careful".
