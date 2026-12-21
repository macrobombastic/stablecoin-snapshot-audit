# Traceable stablecoin research across reports and presentations

Status: publication draft. The included numerical examples are synthetic. This article describes a locally tested open-source workflow; it does not report current markets or validated institutional adoption. External publication has not been performed.

A stablecoin research note needs more context than an exported quote: which asset was requested, when the observation was updated, what the metric means, which values are unavailable and which conclusions the observations can support. That context should travel when the author moves a figure into a slide or article.

Stablecoin Snapshot Audit is a bounded implementation of that workflow using the public CoinMarketCap API and an official U.S. Treasury feed. It examines a selected universe of up to ten reviewed USD-referenced assets — including USDT, USDC, Dai, RLUSD, PYUSD, USDG and USDe — and turns one checked run into a browser-readable brief, an editable presentation, an article draft, figure exports and machine-readable data.

## The question sets the data requirement

The recipe asks what the available observations show for the selected assets at a stated snapshot and what needs checking before reuse. Current quotes can support a reference-price comparison and a description of reported market fields. They cannot establish a weekly trend, a historical depeg duration, payments adoption or verified reserves.

The implementation preserves that boundary in the generated text. Factual observations link to the fields and calculation behind them. The author's interpretation has a separate section, and missing or stale inputs do not become confident findings.

## One observation pack supplies all formats

One CoinMarketCap API v3 quote batch requests explicit numeric IDs and USD. It returns reported price, circulating supply, rolling 24-hour trading volume, market capitalization and timestamps. The collector validates identities and currency before producing any result.

The source quote time, asset-record update, actual input receipt and generation time are distinct. An independent circulating-supply observation time remains unknown when the source does not supply one. A successful response alone is not treated as proof that every number is fresh.

The resulting research pack supplies the CSV/JSON, HTML brief, native PowerPoint objects and PNG/SVG figure. The presentation renderer does not fetch another market snapshot. Every exported artifact carries the run identity, while the manifest records sources, rules, versions and file fingerprints.

![Synthetic signed deviations from a USD 1 reference, with source times and interpretation limits.](../examples/research-light/snapshot.png)

Figure: independently invented fixture observations, evaluated at 2026-01-05T12:00:00Z. Source shape: CoinMarketCap API v3 latest quotes. All values are illustrative, not recorded market prices.

## Missing observations remain inspectable

The second fixture deliberately supplies an older USDT quote, omits USDC and leaves Dai's price unavailable while reporting zero trading volume. The absent observation remains a row. The null price does not become zero. The measured zero volume remains zero. The chart preserves gaps and the generated pack exits with an explicit partial status.

That scenario is useful for reviewing how the report behaves when its inputs are incomplete. It is not evidence that these exact failures occurred at the provider or in the market.

## Macro context keeps its own definition

The supporting Treasury input is a 13-week bill annualized coupon-equivalent yield. It has a calendar observation date, with no invented exact publication time. It is shown separately from the token's signed deviation relative to a USD 1 reference. Neither a return spread nor an issuer-income explanation is derived from those different measures.

## Presentation is part of verification

The editable deck contains native text, a table and an embedded-data chart. The PNG is a separate static object for insertion into another presentation. The HTML report provides the entry point and export links. Two restrained themes support screen reading and monochrome reuse.

Local verification checked both data and rendered artifacts. Cross-format tests compare values, missingness and run identities. Browser inspection checks export links and responsive layout. Import/re-export in a presentation reader checks that the table and chart remain native. A discovered signed-bar rendering issue was corrected and the resulting figure inspected; XML validity alone was insufficient evidence of visual correctness.

## Reproduce the synthetic example

From the project directory:

```bash
uv sync --frozen --python 3.11
uv run --frozen python run.py --mode fixture --output out/article-example
uv run --frozen python tools/verify_artifacts.py out/article-example
```

Open `out/article-example/report.html`, then reuse `presentation.pptx`, `article.md` or the source-labeled figure. The generated manifest identifies the exact source revision and renderer versions. The [validation record](icm/VALIDATION.md) documents what was executed and what remains untested. Live access requires a locally configured CoinMarketCap API key with suitable entitlement and usage rights; real output is excluded from public samples.

The remaining product question is whether this bounded recipe replaces a meaningful step in an analyst's actual research process. Public institutional publication patterns informed the formats, but they do not prove demand for the chosen snapshot. Target-user reuse and the right question must be tested before expanding the tool.

[CoinMarketCap API documentation](https://coinmarketcap.com/api/documentation/) · [Treasury feed documentation](https://home.treasury.gov/treasury-daily-interest-rate-xml-feed) · [Local repository README](../README.md)
