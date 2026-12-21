# Stablecoin snapshot — executive brief

**SYNTHETIC DEMONSTRATION · DRAFT**

Question: What do these USD-referenced assets show at this snapshot, and what needs checking before reuse?

Run: `fixture-20261220T235522Z-5008f7a5`  
Evaluated: 2026-01-05T12:00:00Z  
Generated: 2026-12-20T23:55:22.971342Z

## What the checked observations show

- **F-825** — USDT was quoted at USD 1.000200 per token at 2026-01-05T11:59:55Z; its signed deviation from the USD 1 reference was 2.00 basis points. Source: CoinMarketCap API.
- **F-3408** — USDC was quoted at USD 0.999800 per token at 2026-01-05T11:59:55Z; its signed deviation from the USD 1 reference was -2.00 basis points. Source: CoinMarketCap API.
- **F-4943** — DAI was quoted at USD 0.999000 per token at 2026-01-05T11:59:55Z; its signed deviation from the USD 1 reference was -10.00 basis points. Source: CoinMarketCap API.
- **F-29470** — USDe was quoted at USD 1.000100 per token at 2026-01-05T11:59:55Z; its signed deviation from the USD 1 reference was 1.00 basis points. Source: CoinMarketCap API.
- **F-34387** — RLUSD was quoted at USD 0.999900 per token at 2026-01-05T11:59:55Z; its signed deviation from the USD 1 reference was -1.00 basis points. Source: CoinMarketCap API.
- **F-27772** — PYUSD was quoted at USD 1.000000 per token at 2026-01-05T11:59:55Z; its signed deviation from the USD 1 reference was 0.00 basis points. Source: CoinMarketCap API.
- **F-33793** — USDG was quoted at USD 0.999700 per token at 2026-01-05T11:59:55Z; its signed deviation from the USD 1 reference was -3.00 basis points. Source: CoinMarketCap API.
- **F-26081** — FDUSD was quoted at USD 1.000300 per token at 2026-01-05T11:59:55Z; its signed deviation from the USD 1 reference was 3.00 basis points. Source: CoinMarketCap API.
- **F-19891** — USDD was quoted at USD 0.999600 per token at 2026-01-05T11:59:55Z; its signed deviation from the USD 1 reference was -4.00 basis points. Source: CoinMarketCap API.
- **F-36148** — USD1 was quoted at USD 1.000400 per token at 2026-01-05T11:59:55Z; its signed deviation from the USD 1 reference was 4.00 basis points. Source: CoinMarketCap API.
- **F-TREASURY** — The separate U.S. Treasury 13-week bill coupon-equivalent quote was 4.00% per year on 2026-01-02. This is not stablecoin yield. Source: U.S. Treasury.

## Reference-price figure

![Price deviation from the USD 1 reference; source, dates and data warnings are inside the figure.](snapshot.png)

Source: CoinMarketCap API. Basis points relative to USD 1; this is a point-in-time comparison, not historical peg stability.

## Selected observations

| Asset | USD/token | Supply (tokens) | Volume (USD, rolling 24h) | Market cap (USD) | Quote time (UTC) | Data status |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| USDT | 1.000200 | 120000000000 | 42000000000 | 120024000000 | 2026-01-05T11:59:55Z | Complete quote checks |
| USDC | 0.999800 | 50000000000 | 7000000000 | 49990000000 | 2026-01-05T11:59:55Z | Complete quote checks |
| DAI | 0.999000 | 5000000000 | 120000000 | 4995000000 | 2026-01-05T11:59:55Z | Complete quote checks |
| USDe | 1.000100 | 1000000000 | 10000000 | 1000100000 | 2026-01-05T11:59:55Z | Complete quote checks |
| RLUSD | 0.999900 | 1100000000 | 11000000 | 1099890000 | 2026-01-05T11:59:55Z | Complete quote checks |
| PYUSD | 1.000000 | 1200000000 | 12000000 | 1200000000 | 2026-01-05T11:59:55Z | Complete quote checks |
| USDG | 0.999700 | 1300000000 | 13000000 | 1299610000 | 2026-01-05T11:59:55Z | Complete quote checks |
| FDUSD | 1.000300 | 1400000000 | 14000000 | 1400420000 | 2026-01-05T11:59:55Z | Complete quote checks |
| USDD | 0.999600 | 1500000000 | 15000000 | 1499400000 | 2026-01-05T11:59:55Z | Complete quote checks |
| USD1 | 1.000400 | 1600000000 | 16000000 | 1600640000 | 2026-01-05T11:59:55Z | Complete quote checks |

## Analyst interpretation — author review required

Author input required. Add a supported interpretation after reviewing the observations and limitations.

Author-supplied interpretation is not verified by this tool. Manual edits do not update other exports.

## Data issues

No warning-level issues under the declared operational rules. This is not a financial-risk assessment.

## Separate macro context

13-week Treasury bill coupon-equivalent yield: 4.00% per year.
Observation calendar date: 2026-01-02. Exact observation/publication time is unknown.
Source: U.S. Treasury; this is not stablecoin yield or a comparable realized return.

## Methodology and limitations

Signed price deviation = (price_usd / 1 - 1) × 10,000. Missing/invalid values remain null. Raw financial values are decimal strings in JSON; CSV nulls are blank. Display rounding uses ROUND_HALF_UP.

- The selected universe is not complete stablecoin-market coverage or an automatic market-cap ranking.
- One snapshot cannot establish a trend, depeg duration or historical peg stability.
- Reported trading volume is not order-book liquidity or execution depth.
- Reported circulating supply and market capitalization do not independently verify reserves.
- An independent circulating-supply observation time is unknown.
- A USD 1 price reference is not a redemption guarantee or solvency assessment.
- Treasury context has a separate calendar date; its annualized rate is not stablecoin yield.
- Freshness limits are configurable operational defaults, not financial risk grades or provider SLAs.
- All generated material is draft; analyst interpretation and publication require human review.

## Sources and reproduction

- [CoinMarketCap API documentation](https://coinmarketcap.com/api/documentation/)
- [U.S. Treasury daily interest-rate feed](https://home.treasury.gov/treasury-daily-interest-rate-xml-feed)
- [Data CSV](snapshot.csv), [data JSON](snapshot.json), [claim lineage](findings.json), [quality rules/issues](quality.json), [run manifest](manifest.json).

Tool version: 0.2.0; source revision: `sha256:2655f8ed63d3c877d5e25db4222d1b024143d8267cce89c40c8bc953e0b7c7fb`.

```bash
python run.py --mode fixture --symbols USDT,USDC,DAI,USDe,RLUSD,PYUSD,USDG,FDUSD,USDD,USD1 --scenario baseline --theme research-light --stale-seconds 300 --macro-stale-days 7 --output out/reproduction
```

Reproduce with the recorded mode, scenario, rules and theme in manifest.json. A later live request observes a new snapshot; raw live data is not redistributed by this repository.
