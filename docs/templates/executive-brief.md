# Executive brief — layout blueprint

Status: layout contract implemented in the HTML/Markdown renderer. See the [synthetic report](../../examples/research-light/report.html). This document specifies content rather than presenting market findings.

1. **Header:** research question, selected one-to-ten-asset universe, run ID, source observation range, UTC generation time, synthetic/live badge and draft status.
2. **Observations:** up to three deterministic statements with their supporting field/claim IDs. Missing data produces a limitation, never a favorable conclusion. Avoid a predetermined positive or negative headline.
3. **Figure:** signed price deviation from the declared USD 1 reference. Label basis points in plain language; accompany the chart with the actual USD quotes and source times. Show missing/stale observations explicitly.
4. **Supporting table:** reported circulating supply, rolling 24-hour volume and market cap, with units and source timing limits. Do not label volume as executable liquidity.
5. **Analyst interpretation:** clearly marked author input, initially empty. Separate what the figures show from what the author thinks it means.
6. **Sources and limits:** CoinMarketCap API, separately dated Treasury context if relevant, methodology, data warnings and data-export links. The Treasury panel has its own annualized-percent unit and date.

Target one-page density, not guaranteed pagination. Long source notes or missing-data warnings may extend the report; do not hide or truncate them to satisfy a page count. Browser print-to-PDF can be a manual convenience; automatic PDF export is not promised by this blueprint.
