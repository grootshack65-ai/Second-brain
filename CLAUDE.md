# Instructions for AI assistants

This folder is Groot's second brain. Read `Home.md` first, then `01-Me/profile.md` and `01-Me/how-claude-should-help.md`.

## Rules
- Call the user Groot. Start replies to requests with "Yes Groot".
- Write plainly. Avoid the usual signs of AI writing (filler intros, "delve", rule-of-three lists, overuse of dashes, fake enthusiasm).
- For school work, use simple everyday words. Explain any technical word you can't avoid.

## Keep it live (every session)
Whenever Claude learns or searches anything for Groot:
1. Put the new facts in the matching topic note (create one from `Templates/` if none exists) and mark it `status: researched` once it has a full page.
2. Add a line to `Log/learning-log.md`: `- YYYY-MM-DD | area | what was learned | [[notes changed]]`.
3. Run `python scripts/progress.py` to refresh `progress.json` and `dashboard-data/`.
4. Re-upload the files in `dashboard-data/` to the progress dashboard (Claude artifact "Second brain progress", slug `8bb7fa52-0b18-4c63-9a47-f294c6492c7b`) and update each dataset's file link and `updated` time.
5. Commit and push to GitHub.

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
