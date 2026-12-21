# Stablecoin Snapshot Audit — product surface

Status: local v1 implemented. Visuals created on 2026-12-20 UTC with the built-in image_gen tool. All labels are English. Board 05 explains the implementation; boards 01–04 retain their original proposal labels as historical design records. [Original prompts](PROMPTS.md) are retained beside the images. [Validation](../icm/VALIDATION.md) records execution separately.

## The implemented local assembly

![Local v1: demo/live launchers choose synthetic files or public API inputs; one shared Python pipeline writes reports, editable slides, figures/data and evidence/context.](05-local-v1-assembly.png)

[Open the implementation whiteboard](05-local-v1-assembly.png). The key goes only to the authenticated CoinMarketCap API request. Treasury is public and key-free. The browser consumes local exported files; it never receives the key. Both modes use the same validation, calculations and renderer inputs.

## One sentence

Turn a bounded stablecoin research question into a source-backed brief, editable slides and reusable figures.

## Revised journey — question to presentation

![Proposed journey: define the question, build checked evidence, add analyst interpretation, then reuse one pack as a brief, slides or article.](04-research-to-presentation.png)

[Open the revised workflow](04-research-to-presentation.png). Read the [product story](../PRODUCT_STORY.md) and [three template blueprints](../templates/README.md) for the complete user task.

This board reflects revision 2: question and audience → supported evidence and analysis → analyst review/interpretation → report, presentation or article. All formats reuse one run. It is a design proposal, not a working interface. The old overview and technical build below predate the added report/slide/article renderers; they remain as earlier design records. The measurement example remains applicable.

## Who it is for and what they receive

An analyst preparing stablecoin research receives a browser-readable executive brief, editable meeting slides, an article draft, figure exports and data/source notes. The proposed tool brings together CoinMarketCap API observations and a separately dated U.S. Treasury reference rate, then checks asset identity, timing and missing values. Human interpretation is explicit author input; a current snapshot cannot establish a weekly trend.

This is the intended workflow. Whether it replaces meaningful work for a target user remains a hypothesis being tested.

## 1. Earlier product overview

![Proposed flow: collect CoinMarketCap and Treasury inputs, check assets/timing/missingness, and produce a dated research brief.](01-product-overview.png)

[Open the first whiteboard](01-product-overview.png).

Collect the observations. Check that they refer to the intended assets, have usable dates and retain anything missing. Produce one brief with a spreadsheet file, chart, sources and data warnings. The analyst reviews and reuses the result.

The diagram is a concept, not a screenshot of a working product. Its small chart/table symbols are schematic.

## 2. Read the numbers correctly

![Synthetic example: a token price of USD 0.999 and a 13-week Treasury bill rate of 4.00 percent per year, with separate dates and units.](02-reading-the-numbers.png)

[Open the worked-example whiteboard](02-reading-the-numbers.png).

Every value in this example is invented. A token at USD 0.999 is 0.1% below a declared USD 1 reference. The Treasury number is an annualized coupon-equivalent rate with its own observation date. The report presents these measurements with separate labels and dates. It does not derive a stablecoin return or yield spread from them.

The precise inputs, definitions, quality rules and failure behavior remain in the [specification](../icm/SPEC.md) and [architecture](../icm/ARCHITECTURE.md). The images simplify navigation to that detail while preserving the distinction between the measurements.

## Short spoken explanation

“An analyst has a defined research question and needs to present the answer. This local recipe collects and checks a small set of observations, gives the analyst a source-backed evidence pack, and reuses it across a brief, editable slides and an article draft. The analyst supplies and reviews the interpretation. The current snapshot supports descriptive observations; historical or causal conclusions require additional evidence.”

## 3. Earlier technical build — acquisition still applies; outputs expanded

![Proposed technical build: one Python command chooses fixture files or live APIs; both feed shared validation, quality/calculation and local file export.](03-technical-build.png)

[Open the technical whiteboard](03-technical-build.png).

1. A local Python command selects one acquisition mode.
2. Fixture mode loads synthetic JSON/XML and uses no key or network. Live mode requests CoinMarketCap JSON with a local key and Treasury XML without an extra key.
3. Both modes feed the same Python validation, quality and calculation steps. The collector changes; the rules do not.
4. The program writes data, source/quality metadata and a report/chart to local files. Missing data remains visible; fatal failures stop instead of switching modes.

The small key arrow points only to the CoinMarketCap request. Credentials are read from the environment or local `.env`, never exported. Tests and CI use fixtures. Exact handling remains in the [architecture](../icm/ARCHITECTURE.md); this board is a proposed design, not an implemented runtime.
