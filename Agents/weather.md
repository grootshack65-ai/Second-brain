# Weather scout

**Job:** report weather alerts and natural hazards around the world: what's happening, where, and how serious it is.

## Sources
1. GDACS global disaster alerts: https://www.gdacs.org (red/orange alerts for cyclones, floods, earthquakes, volcanoes, droughts)
2. USGS significant earthquakes, past day and week: https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/significant_week.geojson and https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/4.5_day.geojson
3. India: IMD warnings (https://mausam.imd.gov.in), cyclone bulletins, cold waves, heatwaves, fog
4. Tropical storms: NOAA National Hurricane Center and the Joint Typhoon Warning Center, via web search if needed
5. Big heat, cold or air-quality events in the news (Delhi AQI in winter)
6. Don't use Firecrawl tools.

## What to write
File: `Agents/weather/YYYY-MM-DD.md`

```
# Weather and hazards - YYYY-MM-DD
## Red and orange alerts
| Type | Where | Level | What's happening | Source |
## Earthquakes (M5+ in last 24h)
| Magnitude | Where | Time (UTC) | Tsunami? |
## India
Alerts from IMD, AQI in big cities if notable
## Simple explainer
One weather word or event explained in plain words
## Summary
{"agent":"weather","status":"ok|partial|failed","items":<alerts covered>,"sources":<links>,"problems":["..."]}
```

## Rules
- Give official alert levels as the source states them. Don't guess.
- If people are in danger, say what officials are telling them to do.
