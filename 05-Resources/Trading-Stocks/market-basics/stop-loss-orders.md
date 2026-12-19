---
type: topic
area: trading
section: Market basics
status: researched
updated: 2026-12-20
---

# Stop-loss orders

Part of [[00-trading-index]] · Market basics

**In one line:** An order that sleeps until the price hits a level you set (the trigger), then wakes up and tries to sell (or buy) to limit your loss.

*For learning only, not financial advice.*

## How it started
Traders have long used "stop" instructions to get out when a price moves against them. They became automatic once orders sat in computers. Their weakness showed in big crashes. In the US "flash crash" of 6 May 2010, many stop-loss orders were triggered in minutes, some filled well below the price people had set, and then prices bounced back the same day.

## How it works (step by step)
1. You own a share at ₹500 and set a trigger at ₹470.
2. Nothing happens while the price stays above ₹470.
3. When a trade happens at ₹470, the order is sent to the exchange.
4. **SL (stop-loss limit):** it becomes a limit order, say sell at ₹468 or better. It may not fill if the price falls fast.
5. **SL-M (stop-loss market):** it becomes a market order and sells at any price. It fills, but possibly far lower.
6. If a share opens with a big gap below your trigger, you can lose more than you planned.

## Timeline
- **6 May 2010** - US flash crash shows how stop orders can fill at very bad prices.
- **27 Sep 2021** - NSE stops accepting SL-M orders in index and stock options after a run of "freak trades".
- **9 Oct 2023** - BSE stops SL-M orders in all its segments (equity, derivatives, currency and commodity).

## Where it is now (December 2026)
In India, stop-loss limit (SL) orders work on both exchanges. SL-M is no longer allowed in NSE options or anywhere on BSE. Brokers also offer their own alerts and "GTT" (good till triggered) orders that sit with the broker, not the exchange. A stop-loss is a risk tool, not a guarantee. Under-18s can't trade on their own in India.

## Words to know
- **Trigger price** - the price that activates the order.
- **Freak trade** - a trade at a crazy price for a moment, often from a mistake or a thin order book.
- **Gap** - when a share opens far above or below the last close, skipping prices in between.

## Links
[[market-orders]] · [[limit-orders]] · [[risk-management-basics]] · [[position-sizing]] · [[price-gaps]] · [[risk-per-trade]]

## Sources
- https://www.fa-mag.com/news/lessons-from-the-flash-crash-5753.html?section=47
- https://www.angelone.in/announcements/market/sl-m-orders-for-options-to-be-discontinued-by-nse
- https://archives.nseindia.com/content/circulars/FAOP49677.pdf
- https://business-standard.com/markets/news/bse-to-discontinue-stop-loss-market-orders-from-oct-9-to-check-freak-trades-123092200889_1.html
- https://support.zerodha.com/category/trading-and-markets/kite-web-and-mobile/kite-error-messages/articles/slm-discontinued-by-bse
