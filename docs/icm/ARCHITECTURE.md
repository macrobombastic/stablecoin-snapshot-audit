# Stablecoin Snapshot Audit — v1 architecture

Status: revision 2 authorized and implemented locally on 2026-12-20 UTC. See [validation](VALIDATION.md) for executed checks and remaining release limits. The owner explicitly authorized the complete local build and supplied a live-test key. New presentation outputs replace the earlier standard-library-only rendering assumption.

Start with the [local-v1 assembly whiteboard](../whiteboards/05-local-v1-assembly.png), [product story](../PRODUCT_STORY.md) and [templates](../templates/README.md). Earlier boards retain their proposal labels as design history; board 03 predates the full presentation output stage.

## Components and execution

Use Python 3.11+. A small root `run.py` invokes a package under `src/stablecoin_snapshot/`. Modules: offline universe selection, CLI/configuration, source acquisition, source validation/normalization, quality rules and descriptive findings, artifact export, and report/figure/presentation rendering. Acquisition remains standard-library based. Proposed local renderers are Matplotlib for PNG/SVG and python-pptx for native PPTX objects; verify and lock actual versions and transitive dependencies before use. Their documented capabilities are not an executed compatibility test. Reusing Quarto or an existing recipe remains an alternative if a small adapter supplies the required output contract more cleanly.

The same validation, normalization, quality and export path processes synthetic fixtures and live responses. Only acquisition and the fixture evaluation clock differ. Executable commands are in README. Local launchers open the completed report after generation; the browser never receives credentials.

## Research and authoring flow

The recipe binds one explicit question, universe, calculation set and template version. It checks source coverage before promising a finding. No free-text research agent, model API or arbitrary report engine is included. The static report is the consumer's entry point; all data acquisition happens before it opens.

After validation, build one in-memory research pack: normalized observations, quality issues, field definitions, a shared figure specification, deterministic descriptive statements and their input references. Keep statements of fact separate from empty analyst-commentary fields. All output renderers consume this pack; none makes source calls or independently recomputes headline values. Distinct asset and macro observation times remain visible.

Template selection changes layout for an executive reader, presenter or article author, not the underlying dataset. Two generic theme definitions control styling. Match the documented template slots rather than attempting to ingest arbitrary bank slide masters. Python rendering produces draft deliverables; human editing/review occurs in the destination applications. Edits are not automatically reconciled back into other formats.

## Source contracts

### CoinMarketCap

One batch GET to `https://pro-api.coinmarketcap.com/v3/cryptocurrency/quotes/latest` with selected numeric catalog IDs and `convert=USD`. The packaged assets.json defines ten reviewed identities; universe.py validates `--symbols` and resolves canonical spelling/IDs offline before credential access. User order is preserved and defaults select all ten. Authenticate via the documented `X-CMC_PRO_API_KEY` header. Fixture mode never reads a key or environment file. Live mode accepts the environment value before an exact local `.env` field; parsing never executes/interpolates shell text or prints secret values.

Validate the success envelope and v3 array shape, exact ID/symbol set, one USD quote per record and required types. No runtime map request is needed for the reviewed selected universe. An exploratory unsupported map filter returned an unfiltered response during research; successful HTTP alone is insufficient identity validation. Missing configured assets are explicit partial rows; extra/duplicate/mismatched IDs or currencies are fatal.

The expected quote request consumes one credit for any supported selection: the documented batch is 250 returned assets per credit and one USD conversion. There is no runtime discovery request. Preserve reported `status.credit_count`; do not infer charges for a response that has no credit metadata. One initial attempt plus at most one bounded retry for transient 429/5xx/network failures is permitted, with sanitized diagnostics, timeout and total runtime bounds. Never retry authentication/entitlement or semantic schema failures; never fall back to a keyless mode silently.

### Treasury

GET `https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml?data=daily_treasury_bill_rates&field_tdr_date_value_month=YYYYMM`, using the relevant run month. If the current month has no eligible observation, query the previous month once. No account or key. Cap response size and request time; do not fetch all historical years.

Parse Atom entries and the observed data-services namespaces. Read `QUOTE_DATE` as a date and `ROUND_B1_YIELD_13WK_2` as the reported annualized coupon-equivalent percentage. The research cross-checked these against the official CSV's Date and 13 WEEKS COUPON EQUIVALENT columns. Select the newest nonfuture eligible observation, never assume response ordering. Namespace/field drift and empty data are explicit quality/source errors. Negative finite rates are not automatically invalid.

The source date is not a precise UTC observation/publication instant. Keep a null macro UTC observation field when time is unknown; keep retrieval/generation times in UTC. Do not substitute three-month CMT par yields, bank-discount rates or weighted-average outstanding-debt coupon statistics.

## Output contract

`snapshot.csv` and JSON records carry asset ID, symbol, source, quote currency, source endpoint/version, reported price/supply/volume/market cap, quote and asset-record update times, retrieval time, derived signed peg deviation, quality flags and the run ID. Independent supply observation time remains null when absent. JSON uses decimal strings for financial quantities and null for unavailable values; CSV uses documented blanks.

`macro.json` preserves the Treasury measure, maturity label, unit, observation date, optional exact source time, retrieval time, source fields and age. `manifest.json` identifies schema/methodology, true generation time, evaluation clock, mode/data kind, sanitized query parameters, source fingerprints, field definitions and freshness defaults. `quality.json` names each issue and its affected fields without collapsing it into a risk score.

`findings.json` contains supported descriptive statements, claim IDs, input-field references, definitions and exclusions; it records draft status with analyst interpretation absent. It never substitutes a stale or missing value into an apparently current finding. A finding cannot refer to an uncollected comparison period.

`report.html` and `report.md` implement the executive-brief layout. HTML is static, with local links to exported files, no remote scripts, fonts, trackers or authenticated requests. Escape all provider/user strings. `article.md` follows the article blueprint with explicit empty interpretation placeholders, generated factual observations, captions and reproducibility notes. No text is automatically published or presented as approved.

`snapshot.svg` and `snapshot.png` show the selected asset price deviations and data-quality context using the shared figure specification. PNG target is 1600 × 900; SVG has corresponding scalable geometry. Include essential source/time/unit/mode/run notes within the figure. Macro rate/date are a separately labeled supporting panel or report section, never a shared-axis yield comparison. Missing values are labeled/hatch-marked rather than plotted as zero; no historical-stability or execution-liquidity claim. Use a headless local plotting backend with available fonts/fallbacks, no network chart service or model-generated data chart.

`presentation.pptx` follows the five-slide blueprint, using native text/table shapes and one native category chart with embedded numeric data from the shared figure specification. Preserve declared decimal precision in data files and documented display rounding; conversion to chart numeric values must not change the stated measurements. Missing or invalid values require explicit labels and no fabricated zero bar. Use native slide objects rather than a screenshot of the whole slide. Essential sources, draft/mode/date/run labels are visible on the relevant slides; notes may hold supplementary explanation. No macros, API keys, live data links or external-workbook dependency. Standalone PNG exports remain static alternatives for insertion into another deck.

All artifacts reference the same run, methodology, template/theme version and quality state. The manifest includes renderer versions and output-file fingerprints. A staged output batch prevents consumers reading half of a snapshot. A required renderer failure must not publish an apparently complete pack. Do not overwrite an existing nonempty run directory silently. Real raw API captures stay in an ignored local location; fixtures are synthetic and independent.

## Failure behavior and verification

Fatal failures emit sanitized stderr and no apparently complete dataset. Recoverable gaps produce explicit partial artifacts and exit 2. Fixture baseline and missing/stale scenarios exercise the real normalization path. Test null versus zero, duplicate/extra/missing IDs, wrong symbols/currency, malformed envelopes, future times, coarse supply timing, quote-age boundaries, out-of-order Treasury entries, absent/renamed fields, date-only semantics and the previous-month boundary.

Freeze fixture evaluation time while retaining truthful execution/generation receipts. Compare deterministic record/quality results independently of run-specific receipt metadata. CI runs only offline unit/fixture checks. A later authorized keyed smoke test validates access separately from the already successful research keyless probe.

Presentation checks compare exported claim/figure/table values with the research pack, including degraded scenarios and both themes. Inspect the PPTX ZIP/XML for editable objects, embedded chart values, escaped content and absence of external data dependencies; explicit source hyperlinks are permitted. Inspect generated PNG/SVG/HTML for readable warnings, source notes and clipping. Then open/edit/save a sample deck in a named target application; visual compatibility is a separate manual release check, not inferred from XML validity. Do not promise byte-identical PPTX/PNG across environments or that a native chart looks pixel-identical in every editor.

## Delivery layout and release

The implementation contains `src/`, synthetic `examples/`, semantic/export `tests/`, Python renderer/theme modules, locked dependency metadata, `.env.example`, `.gitignore`, a standalone CI workflow and root `run.py`. Local macOS launchers under scripts/ open the completed report. The Markdown files under docs/templates specify layouts; render.py, slides.py and themes.py implement them. Tools verify artifact consistency, record an actual offline terminal demo and regenerate synthetic examples while preserving backups. README follows the agreed problem/demo/fixture/live/output/method/official-link order; four ICM documents stay centralized.

MIT applies to original code/themes and synthetic examples. Actual live data and credentials stay ignored. A local source/wheel build is not an external publication. Validation records measured fixture/live behavior, browser checks and reader import/export. Managed nontechnical refresh, actual bank deployment and customer adoption remain unresolved; the static report does not remove installation constraints.


## Patch display behavior — 2026-12-21 UTC

The CLI selects human output only for TTY stdout, or explicit --human. Explicit --json wins over TTY detection. Success JSON retains existing fields and adds reported_api_credits. Sample credits are actual zero, not the synthetic provider envelope credit field; live credits preserve the reported value. Errors remain sanitized structured stderr. --sample and --mode are mutually exclusive argparse selectors for the same acquisition mode. The native PPTX chart uses a symmetric nice-tick grid with explicit major unit and unlinked whole-basis-point tick formatting. Embedded observations and exact CSV/JSON quantities remain unchanged.
