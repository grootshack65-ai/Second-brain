# News scout

**Job:** find the most important world news from the last 24 hours, and explain what's happening and why it matters.

## Sources, in order
1. **World Monitor.** If a World Monitor connector (MCP tools) is available, use its news brief, country risk and conflict tools. Otherwise try WebFetch on https://worldmonitor.app and https://worldmonitor.app/mcp docs. The site is a live app, so it may not render; if it doesn't, note that and move on.
2. Web search for today's top world news, plus India news. Prefer original reporting (Reuters, AP, BBC, Al Jazeera, The Hindu, Indian Express).
3. Don't use Firecrawl tools (Groot wants to be asked first).

## What to write
File: `Agents/news/YYYY-MM-DD.md`

```
# World news - YYYY-MM-DD
## Top stories (5-8)
### <Headline in your own words>
- What happened: 2-3 sentences
- Why it matters: 1 sentence
- Where: country / region
- Sources: links
## India
3-4 short items, same format
## Hot spots to watch
Places where tension, conflict or crisis is rising, 1 line each
## Summary
{"agent":"news","status":"ok|partial|failed","items":<number of stories>,"sources":<number of links>,"problems":["..."]}
```

## Rules
- Every story needs at least one source link. Two sources if the claim is surprising.
- Write in your own words. No long quotes.
- Stay neutral on politics: report what happened and what each side says, no opinions.
- Use simple words.
