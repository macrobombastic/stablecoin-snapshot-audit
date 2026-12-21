# Stablecoin Snapshot Audit — v1 specification

Status: revision 3 implemented for the owner's pre-publication refinements on 2026-12-20 UTC. The owner authorized a configurable ten-asset universe, a lighter repository root and a value-first README. The earlier full-build authorization and live-key verification remain in effect. Historical analysis remains outside scope.

## Problem, user and evidence

Hypothesis: a research analyst/developer preparing a stablecoin brief repeatedly checks asset identity, quote timing, units, missing values and macro context before producing a reusable data artifact. Public research repositories show related stablecoin/macro preprocessing, while existing tools already provide monitoring and normalized exports. This is a bounded Path A experiment, not validated institutional market fit.

The owner's clarified job includes turning analysis into a meeting presentation, report or article. [Additional research](../research/workflow-findings.md) found institutional report/slide/data publication patterns and concrete template-layout friction. It supports investigating the complete workflow, not an assertion that bank analysts want this exact three-asset snapshot. The consuming user should be able to open, inspect and reuse artifacts without a terminal. Technical generation and nontechnical consumption are distinct.

Close alternatives include [PegScope](https://github.com/wesleyhawes/pegscope-cmc-hackathon), [Pharos](https://github.com/TokenBrice/pharos-watch), [open-defi-data](https://github.com/ConorsCode/open-defi-data), the [official CoinMarketCap CLI](https://github.com/OpenCMC/CoinMarketCap-CLI) and existing [stablecoin/T-bill research](https://github.com/Guannings/stablecoin-treasury-bill-yields). Quality flags, offline demos and the three selected assets are not unique features. The proposed result is a small explicit research-input contract combining eligible sources with reproducible artifacts; its adoption remains to be tested.

## v1 result and boundaries

One read-only Python CLI produces a research pack for one through ten reviewed USD-referenced assets with CoinMarketCap prices, reported circulating supply, rolling 24-hour USD volume, market cap, source times, signed USD-reference deviations and quality flags. The default [catalog](../ASSETS.md) covers USDT, USDC, Dai, USDe, RLUSD, PYUSD, USDG, FDUSD, USDD and USD1. `--symbols` selects a subset in user order; `--list-assets` resolves reviewed identities offline. A separately dated official 13-week Treasury-bill coupon-equivalent quote supplies supporting macro context.

Outputs are `snapshot.csv`, `snapshot.json`, `macro.json`, `manifest.json`, `quality.json`, `findings.json`, `report.html`, `report.md`, `article.md`, `presentation.pptx`, `snapshot.svg` and `snapshot.png` in a selected output directory. Every format consumes the same run without additional provider requests. Reports identify source, run, mode, units, windows, methodology and limitations.

Three original [template blueprints](../templates/README.md) define an executive brief, a five-slide meeting brief and an article draft. Two initial themes, Research Light and Print Mono, vary styling. `report.html` is a static local entry point linking to the pack; the PPTX offers editable text/tables and one native chart with embedded data. PNG is a static reusable figure. Article prose is an editable factual draft with explicit empty analyst-interpretation sections, not a fully argued automatically approved article. No paid language-model or slide API is required.

Excluded: dashboard/server, browser data-refresh interface, alerts, recurring scheduler, arbitrary research prompts or asset discovery, historical stablecoin backfills, cross-chain supply, reserves/issuer-risk ratings, portfolio actions, forecasts, causal tests and stablecoin-versus-Treasury “yield spreads.” Also excluded: automatic publishing, bank-specific branding, arbitrary company-template imports, editable in-browser slide authoring and guaranteed automatic PDF conversion. No third-party paid API or competitor price feed is used.

## Source feasibility

- CoinMarketCap: `GET /v3/cryptocurrency/quotes/latest` with the selected catalog IDs and `convert=USD`. The official description lists Basic and higher access and one credit per 250 assets returned, rounded up. One through ten selected assets therefore share one expected quote credit. Numeric IDs, canonical symbols and slugs were verified with the map operation once during catalog review; runtime needs no map lookup. Exact tested scope and actual returned credits are in [validation](VALIDATION.md).
- Treasury: documented `daily_treasury_bill_rates` XML by month. Select `ROUND_B1_YIELD_13WK_2`, not the bank-discount value. Preserve `QUOTE_DATE` as a calendar observation date. Public XML and official CSV were cross-checked for one captured latest date; no credential is needed.
- FRED and DefiLlama are outside v1 to keep access and lineage narrow. This is not a statement that they lack useful data.

Primary references: [CoinMarketCap cryptocurrency API](https://coinmarketcap.com/api/documentation/pro-api-reference/cryptocurrency/), [Treasury feed](https://home.treasury.gov/treasury-daily-interest-rate-xml-feed), [Treasury measure definitions](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_bill_rates&field_tdr_date_value=2026).

## Modes and acceptance

1. Fixture mode uses synthetic baseline and missing/stale scenarios, no network and no key. Complete in under 30 seconds; measure it. Records and chart geometry repeat at a frozen evaluation clock; actual generation/receipt times remain truthful and may differ between runs.
2. Live mode loads the user's key from environment or `.env`, uses the keyed CoinMarketCap endpoint, and requires no Treasury key. From a supported Python installation, the documented quickstart must complete within five minutes; measure the smoke test when authorized access exists.
3. Default universe and USD quote are exact: reject unexpected, duplicated or mismatched identities/currencies. Keep a row for each requested asset when data is missing rather than silently dropping it.
4. Derive `peg_deviation_bps = (price_usd / reference_peg_usd - 1) × 10000`, only from a valid positive finite price. The USD 1 reference is explicit and is not a redemption guarantee.
5. Keep asset-record update, quote observation, retrieval and generation times separate. An independent circulating-supply observation time is unknown unless supplied; do not invent one from the quote timestamp.
6. Market quotes older than a configurable default of 300 seconds are flagged stale; future times beyond a 60-second tolerance are invalid. These are operational defaults, not provider SLAs or financial-risk thresholds.
7. Macro observations retain their source date. Report calendar age without business-day inference; flag age over seven calendar days by default. Prior-day/weekend context is labeled, not relabeled as a new observation. No silent forward fill.
8. Missing/invalid values remain null with explicit flags; zero remains a measured zero. JSON decimal values use documented decimal strings; IDs/counts retain integer types. CSV nulls are blank and defined in the manifest.
9. Exit codes: 0 complete valid snapshot; 2 written partial/degraded output; 1 fatal input/authentication/identity/schema/source failure where a valid asset snapshot cannot be produced. Missing macro data may produce partial output; no failure switches to fixtures.
10. Baseline quote/quality, a missing asset, null versus zero, stale/future time, exact identity checks, absent USD quote, Treasury empty-month fallback, namespace/field changes and source failures receive meaningful offline tests. No API credentials are required by CI.
11. All templates preserve the run's numbers and caveats. Factual generated statements map to supporting fields/calculations in `findings.json`; failed checks suppress unsupported statements. The analyst's interpretation is visibly separate and initially empty. A current snapshot never generates a historical growth, reserve-health or causal conclusion.
12. The two themes retain readable titles, source/time/unit labels, draft and synthetic/live badges. PNG target is 1600 × 900; PPTX is 16:9. Missing values are not plotted as zero. Check clipping, legibility and grayscale distinction with realistic and degraded data; data warnings cannot be omitted to fit a layout.
13. PPTX creation uses an established free library. Verify editable text/table objects, native chart data and visible source labels. Open/edit/save a generated sample in a target presentation application before claiming interoperability; record exact application/version. Structural ZIP/XML checks alone do not prove visual correctness. No PowerPoint installation is required merely to generate the file; the consuming user's editor/access is separate.
14. Install and lock reviewed local rendering dependencies after approval, then measure fresh setup and fixture export separately. The former standard-library-only assumption no longer applies. No paid service or runtime image-generation model is introduced. If required exports cannot meet the fixture/live targets, report that failure and revise scope instead of silently omitting formats.
15. Select one to ten symbols, case-insensitively and in user order, from the reviewed ID catalog. Reject empty, duplicate or unreviewed symbols before key access or requests. All defaults use ten assets. Selection changes the quote batch, fixture inputs, validation, findings, manifest, reproduction command, chart and table consistently. Keep all five slides and every selected record visible; exercise one, four, eight and ten assets.
16. Keep macOS launchers in scripts/ and remove untested Windows launchers. Ignore out/, dist/ and release archive types. Built archives are local release candidates, separate from the Git source tree; no external push or release is implied by these refinements.

## Publication and adoption test

Use independently authored synthetic fixture responses. Do not commit the research's real CoinMarketCap captures. Live output and article publication remain subject to applicable data terms; code license is chosen before release.

The first article/demonstration follows question → coverage → analysis → human review → presentation/publication artifacts. It makes no price/yield recommendation or claim that a snapshot establishes reserve health. Before expanding scope, observe whether a target user can reuse a figure, edit a slide, trace its values and replace an actual reporting step. Establish who generates fresh observations and whether the snapshot question is useful. If a maintained recipe already delivers this contract with suitable access, adapt or contribute instead. No external outreach or publication has occurred.

## Approval

The owner explicitly gave green light for full local implementation after the revision 2 specification/architecture and template proposal were presented. The owner is unavailable and requested no questions. Continue implementation, local verification and reviewable deliverables autonomously. The supplied key is local-only; no external publication, outreach or paid service is implied. Execution evidence and remaining limits are in [validation](VALIDATION.md).


## Patch usability corrections — 2026-12-21 UTC

The owner authorized the three existing-product corrections after the video review: a readable CLI receipt, --sample alias, and rounded native chart ticks. This changes presentation and access ergonomics; it does not add a source or analysis method. Automated JSON consumers remain compatible: piped stdout defaults to JSON, with explicit --json; terminal users get a human summary, with explicit --human. The sample never reads credentials or makes requests. No human time-savings claim is introduced.
