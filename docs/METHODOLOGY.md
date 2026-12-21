# Methodology and limitations

## Scope and identity

The [versioned catalog](ASSETS.md) defines ten reviewed identities. --symbols selects one to ten of them and preserves the chosen order. It is a curated universe rather than an automatic market-cap ranking. Identity is pinned to CoinMarketCap IDs; runtime checks the returned ID, symbol and USD quote structure. Selected assets have different stabilization mechanisms; sharing a USD reference does not imply equivalent backing or risk.

## Measurements

Signed reference deviation is `(price_usd / 1 - 1) × 10000` basis points. A USD 1 reference is not a redemption guarantee. Reported supply and market cap do not independently verify reserves; trading volume is not order-book depth. A snapshot does not establish historical trends or causality.

All exported financial quantities in JSON are decimal strings, with explicit nulls. CSV missing values are blank; a measured zero stays zero. CSV rows retain source names, timestamps, units, windows, identity, quality flags and run metadata. A missing quote is retained with flags rather than silently removed or converted to zero.

## Time and freshness

Quote observation, asset-record update, actual input receipt and generation times stay separate. Independent supply observation time is unknown. Default quote freshness is 300 seconds, future-time tolerance 60 seconds and macro freshness seven calendar days. These are configurable operational defaults, not provider SLAs. Fixture evaluation is frozen; real generation times are truthful.

Each output carries explicit source attribution and UTC time or the source's date-only observation. Live receipts record the provider endpoint and sanitized request parameters. A shared evidence pack supplies the facts across formats; output fingerprints and factual-claim lineage are retained in the manifest and findings.

## Treasury context

The U.S. Treasury source supplies the **13-week bill coupon-equivalent yield**, field `ROUND_B1_YIELD_13WK_2`, with its source calendar date. It is an annualized percentage, not the bank-discount rate, stablecoin yield, realized return or a causal driver estimate. No yield spread, silent forward fill or historical inference is performed. Macro observations remain separate from crypto quote observation times.

## Article and presentation

The article is a factual draft; the analyst supplies the argument and reviews it before use. Author commentary is labeled unverified and never promoted into a calculated finding. External edits to the article or slides do not update the other formats automatically.

PPTX contains native text, tables and chart data. Automated structure checks and LibreOffice import/re-export have been performed. Microsoft PowerPoint UI editing remains untested. See the [validation record](icm/VALIDATION.md) for the exact checks and compatibility limits. Static figures preserve source/date/unit notes but are not interactive dashboards.

## Reproduction and evidence limits

Current snapshots cannot reproduce the same future live market observation. Synthetic fixtures reproduce normalized values and figure semantics, while true execution metadata changes. All checked-in financial observations are independently invented fixtures; they are not current prices, issuer disclosures or copied provider samples.

Offline tests and narrow live verification establish the documented behaviors at the recorded time. They do not establish client adoption, measured time savings, suitability for a bank's deployment policy, universal plan access or every provider endpoint. Research/publication patterns are not customer interviews. The selected user workflow still needs direct reuse evidence.

## Data and software terms

Original code, themes and synthetic fixtures use the [MIT license](../LICENSE). Real provider data retains its applicable source terms; do not assume public redistribution rights from the code license or successful API access. Live output and local credentials are ignored by Git. Read the [dependency and data terms](DEPENDENCIES.md) before redistribution.

No paid third-party API, remote chart service, model API, telemetry, automatic publishing or hosted account is required. CoinMarketCap API and Treasury receipts remain separately attributable.
