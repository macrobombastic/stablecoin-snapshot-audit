# Whiteboard generation prompts — original briefs

Generated with the built-in image_gen tool on 2026-12-20 UTC. No CLI fallback or external paid API was used. These are conceptual illustrations for a proposal; the second image uses explicitly invented values. All image labels are English.

## 03-technical-build

Use case: infographic-diagram. Generate an actual hand-drawn technical whiteboard image, landscape 16:9, crisp readable dark marker writing on a white surface with very subtle texture. Restrained blue/teal accents, amber only for failure notes. Same calm hand-drawn engineering-explainer aesthetic as a clean product whiteboard. This is for a product marketer learning how the proposed application will be assembled. Prioritize a correct, sparse, easily followed architecture over decorative complexity. No people, hands, photographs, logos, watermark, 3D perspective or real market numbers.

Exact title: "Stablecoin Snapshot Audit: technical build". Under it a clearly legible tag: "PROPOSED DESIGN". Subtitle: "Python 3.11+ / Runs on your computer".

Main flow left to right with four balanced columns. Column 1 is a terminal rectangle labeled "1. RUN". Inside show "run.py" and "Choose fixture or live". Its outgoing arrow forks into TWO mode-specific cards in column 2. At the fork place the small label "Choose one". Do not depict both modes being executed together.

Column 2 heading: "2. LOAD INPUTS". Upper blue card: "FIXTURE MODE", then "Synthetic JSON + XML", then "Offline / no key". Lower teal card: "LIVE MODE", then two compact source lines "CoinMarketCap API -> JSON" and "U.S. Treasury feed -> XML". Place a small key icon next to a short side note "API key: env or .env" that points ONLY to the CoinMarketCap API line. Below the Treasury line write "Public / no key". Do not draw any arrow from the key note to fixture mode or the output. The live sources are clearly labeled source systems, not Python libraries. All mode arrows flow FORWARD from inputs and merge into column 3; do not draw an arrow from live back to fixtures.

Column 3 heading: "3. SHARED PYTHON PIPELINE". Small package caption: "src/stablecoin_snapshot/". Two vertically stacked processing rectangles, with an arrow from first to second. First rectangle: "Normalize + validate" with smaller text "IDs / USD / fields / source times". Second rectangle: "Check quality + calculate" with smaller text "Missing + stale flags" and "Price gap from USD 1". A small adjacent note reads "Treasury rate stays separate". BOTH fixture and live mode feed the SAME first processing rectangle. Show these steps as local Python code, not an LLM or hosted service.

Column 4 heading: "4. WRITE FILES". Arrow from the second processing rectangle to a neat stack of THREE output cards. Card one heading "Data" and text "snapshot.csv / snapshot.json" and "macro.json". Card two heading "Evidence" and text "manifest.json / quality.json". Card three heading "Report" and text "report.md / snapshot.svg". Bottom caption: "Saved on your computer". Never include a key in the output cards.

Two concise bottom notes, outside the main flow. Amber note: "Partial data: visible flags / Fatal error: stop". Blue note: "Tests + CI use fixtures only". A final small footer states "Modes never switch silently. Keys stay out of output files." This summarizes error behavior without cluttering the flow.

All text must be English, spelled exactly and large enough to read. Always spell CoinMarketCap in full. Keep filenames exact. This is a proposed Python CLI with local file outputs, no server, database, scheduler, wallet, trading, AI model or cloud deployment. Do not invent extra modules or APIs. Use clean connectors with clear direction and enough whitespace. Avoid overlaps, dense paragraphs and exaggerated feature or reliability claims. The essential teaching point is: one command chooses one acquisition mode, then both modes share validation, quality/calculation and export.

## 05-local-v1-assembly

Generation mode: built-in image_gen. New technical diagram of implemented local v1; earlier concept boards retained unchanged.

Use case: infographic-diagram.
Asset type: technical whiteboard explaining an implemented local open-source research pack.
Style: clear hand-drawn whiteboard, landscape approximately 16:9, white background, dark neat marker outlines, restrained blue and teal accents, large readable English lettering, no people, no hands, no room, no logos or watermark.
Exact title: "How the local research pack is built".
Status badge: "LOCAL V1".
Top left entry card: "Run Demo / Run Live". Below entry, clearly branch into two mutually exclusive input modes.
Upper input card: "Fixture mode", then "Synthetic local files", then "No key / No network".
Lower input group has heading "Live mode". Within it show two separate source cards: "CoinMarketCap API" with "Authenticated USD quotes", and "U.S. Treasury" with "Public XML". A small key-note card says "API key stays in .env" with an arrow pointing ONLY into the CoinMarketCap API card. Never point the key at Treasury, the browser, processing output or exported files.
Both fixture and live branches merge into one central large processing card, with heading "Shared Python pipeline" and these three exact lines: "Validate identities + timing", "Calculate supported observations", "Build one research pack".
The central research pack branches into four output cards, arranged as a spacious two-by-two grid at right:
"Executive brief + article" with second line "HTML / Markdown";
"Meeting slides" with second line "Editable PPTX";
"Figures + spreadsheet data" with second line "PNG / SVG / CSV / JSON";
"Evidence + context" with second line "Manifest / Quality / Findings / Macro".
Use a simple document, chart and spreadsheet icon, but no market numbers or invented chart findings.
At the bottom a clean shared strip says exactly "All exports share sources, timestamps and data warnings."
Under that, smaller readable text: "Human interpretation and publication review."
Constraints: all labels in English and verbatim, CoinMarketCap always in full. This depicts local code and files, not a hosted app. No server, database, scheduler, wallet, trading, price/yield comparison, AI model or cloud. Native PowerPoint objects are editable; do not imply that a PNG is an editable chart. No claim of bank adoption, automatic publication, managed live refresh or financial certification. Prioritize readable words, accurate key boundaries, one shared pipeline and generous spacing.

## 04-research-to-presentation

Generation mode: built-in image_gen. New concept image, no input reference images. Earlier boards retained.

Use case: infographic-diagram.
Asset type: conceptual product whiteboard for a research and presentation workflow.
Primary request: Explain the whole proposed user journey from a defined research question through checked observations and human interpretation to reusable report, slide and article deliverables. The viewer is a product marketer learning the area and an analyst who needs a simple surface explanation.
Style: polished hand-drawn whiteboard, white background, very subtle whiteboard texture, clean dark marker outlines, restrained blue and teal accents, amber only for the proposal badge. Landscape approximately 16:9. Flat straight-on illustration; no people, hands, room, logos, watermark or UI screenshot. Sparse composition and very large readable handwritten-print lettering.
Exact title: "From research question to presentation".
Directly underneath, a clear small badge: "PROPOSED WORKFLOW | NOT IMPLEMENTED".
Main diagram: four spacious columns, with simple arrows clearly pointing left to right.
Column one heading: "1. DEFINE". A question card contains exactly "Research question" and "Audience + purpose". Use a simple question-mark/document icon.
Column two heading: "2. ANALYZE". A source card says "CoinMarketCap API". Below it, a checklist card says "Check sources + dates" and "Calculate supported facts". Use small table and magnifying-glass icons. No numeric market values.
Column three heading: "3. REVIEW". A document and human-pencil icon with exactly "Analyst interpretation" and "Check claims + caveats". Visually communicate that the human analyst adds interpretation; do not imply that software invents a thesis or approves publication.
Column four heading: "4. REUSE". Three small vertically stacked output cards, clearly separate:
- "Executive brief" with second line "HTML + CSV".
- "Meeting brief" with second line "Editable PPTX".
- "Article draft" with second line "Markdown + PNG/SVG".
All three output cards are supplied from the reviewed research pack; arrows may branch from one junction inside this final column. Do not depict separate data acquisitions for each format.
Under the flow, a simple horizontal common-data strip says exactly "One research pack. Same numbers across formats."
Bottom small but readable footer: "Sources, dates and data warnings stay visible."
Constraints: all text in English and spelled verbatim, always CoinMarketCap in full. This is a proposed bounded descriptive research recipe, not an implemented platform. No real market values, trend line, forecast, trading controls, bank logos, claimed users, savings numbers, unsupported financial interpretation, server, database, AI model or cloud. Do not promise automatic publication or live refresh. Do not put an annual Treasury yield alongside a price deviation. Favor whitespace, clear hierarchy and simple logic over decoration.

## 01-product-overview

Use case: infographic-diagram. Create a polished hand-drawn whiteboard image for a product marketer learning the domain. Landscape, approximately 16:9. White background, subtle whiteboard texture, clean dark marker lines, restrained blue and teal accents, large highly legible handwritten-print lettering. Straight-on flat view, no people, no hands, no room, no photographic props, no logos or watermarks. The logic must be understandable in 30 seconds. This is a proposed product, not an existing deployed service.

Exact title at top: "Stablecoin Snapshot Audit".
Small clearly legible status tag under title: "PROPOSED WORKFLOW".
Plain-language subtitle: "One command. A dated research brief with sources."

Main diagram: three spacious columns with simple rounded rectangles and hand-drawn arrows from left to right. Keep all labels concise and spelled exactly as provided. Column 1 headline: "1. COLLECT". It contains two separate input cards. Upper card text: "CoinMarketCap API", then "USDT / USDC / DAI", then "Price / Supply / Volume". Lower card text: "U.S. Treasury feed", then "13-week bill rate". Both input cards feed the second column, without implying they measure the same thing.
Column 2 headline: "2. CHECK". Draw a magnifying glass and three short checklist lines: "Right assets?", "Fresh numbers?", "Anything missing?". Tiny calendar/source-note symbols can support the meaning, but do not add words.
Column 3 headline: "3. EXPLAIN". Draw a document with a simple table and schematic chart. The document labels are "Dated research brief", "Spreadsheet + chart", and "Sources + data warnings". Charts are schematic only and contain no market values.

Bottom strip, exact text: "For analysts preparing stablecoin research." Beneath it, smaller but readable: "Treasury rate shown as separate context."

Constraints: all image text is English and verbatim. Always write CoinMarketCap in full. No API paths, code, acronyms such as ETL, risk scores, investment recommendations, promises of savings, claims of proven adoption, real market numbers, trading controls or dashboard UI. Sparse composition, excellent spacing, one clear visual flow. Prioritize readable words and simple product logic over decoration.

## 02-reading-the-numbers

Use case: scientific-educational infographic-diagram. Create a second polished hand-drawn whiteboard for a product marketer learning the exact logic of the proposed Stablecoin Snapshot Audit. Landscape approximately 16:9. White background, faint whiteboard texture, clean dark marker outlines, restrained blue and teal accents, neat highly legible handwritten-print lettering. Flat straight-on illustration, no people, no hands, no room, no logos, no watermark. All numbers are invented examples, never current financial data.

Top exact title: "Read each number in context". Prominent amber-outlined badge directly beneath: "SYNTHETIC EXAMPLE".

Two large separated panels with plenty of whitespace, equal hierarchy. No arrow or mathematical comparison between them.
Left heading: "Stablecoin price". Under heading, a small token icon and very large "$0.999". Beneath: "USD 1 reference", then "0.1% below the reference". This arithmetic is exact: (0.999 / 1 - 1) x 100 = -0.1%. Do NOT display the formula. Small caption near bottom of the panel: "Quote time: 2026-01-05 12:00 UTC". No buy/sell or good/bad color scale.
Right heading: "13-week Treasury bill". Under heading, a simple government-paper icon and very large "4.00% per year". Beneath: "Coupon-equivalent rate", then "Macro context for the report". Small caption near bottom of the panel: "Observation date: 2026-01-02". This is a calendar date, not a UTC timestamp or an exact publication time.

Each panel has its own downward arrow to one shared document outline at the bottom, labeled "One report, with separate labels and dates". Below the report, exact takeaway text: "Price gap and annual yield describe different things."

Constraints: exact English text only, spelled correctly. No extra invented words. The numbers and dates must be visually identical to those above. No suggestion that the stablecoin earns 4%, no subtraction or spread between the two panels, no claim of redemption or solvency, no historical price line, no real-time badge. This is a conceptual teaching whiteboard, not a published research result or product screenshot. Sparse and clear with large type, prioritizing simple logic over decoration.
