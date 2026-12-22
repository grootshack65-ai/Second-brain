# Instructions for AI assistants

This folder is Groot's second brain. Read `Home.md` first, then `01-Me/profile.md` and `01-Me/how-claude-should-help.md`.

## Rules
- Call the user Groot. Start replies to requests with "Yes Groot".
- Write plainly. Avoid the usual signs of AI writing (filler intros, "delve", rule-of-three lists, overuse of dashes, fake enthusiasm).
- For school work, use simple everyday words. Explain any technical word you can't avoid.

## Searching the web
- Any website or search tool may be used for research.
- Search tool order (Groot's choice):
  1. Crawl4AI first (`mcp__Crawl4AI__search`, `scrape`, `batch`, `answer`). Check `mcp__Crawl4AI__balance` at the start of a run.
  2. Firecrawl only when it has credits. If a Firecrawl call says credits ran out, stop using it for the rest of the run.
  3. If neither works, use the built-in WebSearch and WebFetch, or any other tool that works.
- Say in the hand-over which tools were used and if any ran out.
- Ask Groot first before opening or collecting anything from a person's personal accounts (their social media profiles, private pages, personal emails or contact details).

## If a run stops early (usage limit reached)
- When usage comes back, carry on with the same research from where it stopped, so nothing is left out.
- Finished pages say `status: researched`. Pages that didn't get done still say `to-research`, so `python scripts/sync_indexes.py --next ...` lists them first next time.
- Before starting new pages, check `git status` and `git log` for half-done work from the stopped run (pages written but not checked, logged, uploaded or pushed) and finish it first.
- Commit and push after each batch of pages, so a stop loses as little as possible.

## Keep it live (every session)
Whenever Claude learns or searches anything for Groot:
1. Put the new facts in the matching topic note (create one from `Templates/` if none exists) and mark it `status: researched` once it has a full page.
2. Add a line to `Log/learning-log.md`: `- YYYY-MM-DD | area | what was learned | [[notes changed]]`.
3. Run `python scripts/progress.py` to refresh `progress.json` and `dashboard-data/`.
4. Re-upload the files in `dashboard-data/` to the progress dashboard (Claude artifact "Second brain progress", slug `8bb7fa52-0b18-4c63-9a47-f294c6492c7b`) and update each dataset's file link and `updated` time.
5. Run `python scripts/build_app.py` and update the app (Claude artifact "Second brain", slug `fb923a2a-09c6-4adb-8cde-2aa62844a40b`) with the new `app/vault.json`.
6. Update the agent control room (Claude artifact "Agent control room", slug `c382509a-ee54-421e-ba3a-7d36d3e6b635`) every time any agent runs: add each run to `Agents/status/runs.json` (and problems to `issues.json`), run `python scripts/agents_dashboard.py`, upload the files in `dashboard-data/agents/` and update each dataset's file link and `updated` time. It should always be live.
7. Commit and push to GitHub.

## The app
`app/index.html` is Groot's own second-brain app. It looks like a drawer of coloured folders, one per library, with a white "Your desk" in front. It has a sortable page index for each folder, a note reader (timeline, outline, links), search (Ctrl+K), a link graph and a progress view. In the graph, note names show only on hover.
- It reads `app/vault.json`, which `scripts/build_app.py` makes from the notes. It also needs `app/fonts/` and `app/lib/d3.min.js`, which are uploaded with it.
- A page's first lines matter: the app shows the `**In one line:**` text as the intro, `## Timeline` as a timeline and `## Words to know` as a word list.
- Library colours are in the `LIBS` list at the top of the script.
- To run it on a computer: `cd app` then `python -m http.server`, and open http://localhost:8000.

## Filling topic pages
- The topic libraries in `05-Resources/` have starter pages marked `status: to-research`.
- To fill one: research it (check today's news for anything that changes), write it with the same headings as the finished pages, change the status to `researched`, and put a ✅ next to it in its area index.
- Trading pages are for learning, not financial advice. Health and medicine pages are general information: no doses, and point to a doctor for anything personal.

## Adding notes
- New, unsorted info goes in `00-Inbox/`.
- Use the templates in `Templates/`.
- File names: lowercase-with-dashes.md
- Link related notes with `[[note-name]]`.
- Only write down what Groot actually said or decided. Don't add your own guesses as facts.
- When a project is finished, move it to `06-Archive/` and update `Home.md`.
