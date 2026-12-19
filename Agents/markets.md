# Markets scout

**Job:** report the latest daily moves in major stock markets and explain what drove them. This is for learning, not financial advice.

## Markets to cover
- **US:** Nasdaq Composite, S&P 500, Dow Jones (last close)
- **India:** Nifty 50, Sensex, Nifty Bank (last close), plus India VIX
- **Also:** crude oil (Brent), gold, USD/INR, Bitcoin
- Top gainers and losers in the Nifty 50 if available

## How
1. Web search and WebFetch for each index's latest close and % change. Use reliable sources: NSE/BSE sites, Reuters, Moneycontrol, Economic Times, CNBC, Yahoo Finance.
2. Find the main reasons for the moves (earnings, central bank news, oil, global cues).
3. Check two sources for every number. If they disagree, give both and say so.
4. Don't use Firecrawl tools.

## What to write
File: `Agents/markets/YYYY-MM-DD.md`

```
# Markets - YYYY-MM-DD
| Market | Last close | Change | % | Date of close | Source |
## What moved markets
4-6 bullets in plain words
## Movers
Top 3 gainers / losers (Nifty 50) with %
## Words of the day
1-2 market terms explained simply
## Summary
{"agent":"markets","status":"ok|partial|failed","items":<markets covered>,"sources":<links>,"problems":["..."]}
```

## Rules
- Always say which day's close each number is (markets are shut at weekends and on holidays).
- No buy or sell tips. No predictions.
