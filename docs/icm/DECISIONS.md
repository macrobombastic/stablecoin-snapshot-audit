# Stablecoin Snapshot Audit — proposed design decisions

Date: 2026-12-20 UTC. Status: revision 2 choices implemented after explicit owner authorization. Earlier P001–P010 entries document the design rationale; P011 records the local delivery boundary.

## P001 — research recipe instead of another monitor

PegScope, Pharos and other monitors provide strong prior art. A small exported research contract is the proposed outcome; no dashboard, alerts or novelty/superiority claim. Revision 2 adds reusable presentation outputs after the owner's clarified workflow requirement.

## P002 — initial three-asset universe (superseded by P012)

Use explicit CoinMarketCap IDs for USDT, USDC and Dai, verified in the successful quote probe. This keeps identity, output and credit scope reviewable. It is an illustrative research universe, not complete stablecoin-market coverage.

## P003 — direct official Treasury-bill context

Use the 13-week bill coupon-equivalent series from the documented Treasury XML feed. An XML/official-CSV cross-check established the chosen fields for the recorded date. No FRED key or DefiLlama dependency is necessary in v1. Keep the rate/date separate from token pricing and never call it stablecoin yield.

## P004 — explicit time and quality semantics

Separate quote time, asset-record time, unknown supply observation time, calendar macro date and true UTC retrieval/generation. Freshness limits are configurable operational defaults, not financial risk grades or provider promises.

## P005 — synthetic fixtures and no silent source/mode changes

Create independent baseline and missing/stale examples. Preserve the same normalization/export path across modes. Do not copy real source captures into public fixtures or replace live failures with synthetic output.

## P006 — approval and adoption remain separate

The owner delegated topic selection and investigation. This draft records a proposal for a bounded experiment. It does not establish approval of implementation, a public release or validated institutional demand.

## P007 — explain the product visually before the detailed implementation

The owner requested whiteboard images and an easy-to-explain product surface while learning the domain. The [visual overview](../whiteboards/README.md) shows collect → check → explain, followed by a synthetic price/rate example. Exact source, timestamp and failure semantics remain in the specification/architecture. Visuals are conceptual; they do not imply implementation completion or add an approval gate.

## P008 — design from the research question through the final deliverable

The owner requires a simple bank-analyst experience covering analysis, reports, articles and presentations. [Public workflow research](../research/workflow-findings.md) supports examining that whole task, while demand for the chosen snapshot remains unvalidated. Revision 2 selected an executive brief, a five-slide editable PPTX and an article draft with reusable PNG/SVG and CSV/JSON. Three layout specifications and two generic themes kept scope bounded; P011 records their subsequent local implementation.

## P009 — one evidence pack, multiple presentation formats

All outputs use the same normalized run and supported descriptive findings. No extra API fetches per format, paid slide/AI service, fabricated interpretation or automatic publishing. Native PPTX objects provide intended editability; a PNG remains static. Human edits outside the tool do not update other artifacts. The added local renderer dependencies explicitly replace the earlier standard-library-only assumption.

## P010 — a snapshot cannot become a trend report through storytelling

The current recipe lacks comparative history. Do not generate growth, depeg-duration, adoption, reserve-health or causal claims. Confirm the client's actual question and cadence before expanding the data contract. Nontechnical live refresh is an unresolved adoption issue; a readable report does not remove the collector's setup requirements.

## P011 — explicit local-build authorization and measured delivery

After the revision 2 proposal was presented, the owner explicitly authorized the complete local build, supplied an API key and requested no questions while away. Store the key in an ignored local file with restricted permissions. Implement all twelve artifacts, offline synthetic scenarios, both original themes and local launchers. Use MIT for original code/themes and synthetic examples; real provider data does not inherit it. No external publication, paid third-party service or outreach is implied.

Actual keyed v3 success was returned as string `"0"`; accept that and integer zero only. Source observation fractions remain preserved. Market values use bounded decimal inputs and precision 80 for derived deviation. SVG text is outlined for portable display. Explicit native negative-value fill/format settings were required to preserve signed bars/labels in the tested reader; rendering was checked as well as chart values. Microsoft PowerPoint UI and Windows deployment remain untested. See [validation](VALIDATION.md).

## P012 — ten reviewed identities and configurable presentation

The owner requested a wider useful universe, `--symbols`, lighter repository root and a value-first README before publication. Version 0.2.0 defaults to ten assets, using a packaged catalog reviewed against exact map IDs/names/slugs. The map response included ticker collisions and inactive rows; runtime selection therefore resolves pinned IDs locally rather than guessing by ticker or rank. Case-insensitive input preserves canonical spelling and user order. All renderers support one through ten rows, with five slides retained. This is a curated selection, not an automatic market-cap ranking.

The official reference confirms one credit per 250 returned quote assets in one currency, so the ten-asset batch remains one expected credit. Actual returned credits are recorded. Mac launchers moved to scripts/; untested Windows batch launchers were removed. out/, dist/ and release archives stay ignored; future ZIP/wheel assets belong in GitHub Releases. Transparency about adoption and verification remains in methodology/validation rather than the README opening. No external publication is authorized by this change.

## P013 — evidence-led repository presentation and sole ownership

On 2026-12-21 UTC the owner requested a comparison with Canton and established crypto repositories before publication. Review six primary repositories' READMEs/root listings, including three browser-rendered README inspections; retain the [observations and exact source references](../research/repository-presentation-2026-12-21.md). Keep the existing single-tool folder structure, shorten the README and route detailed usage/methodology to dedicated guides. Use actual synthetic report/figure/slide previews, an original static social preview and factual Python/license badges. No borrowed protocol branding, claimed remote CI pass or named additional contributor.

Diogo Campos is the sole named code author/maintainer in the license, package metadata, generated slide properties and CODEOWNERS. Publication still requires authentication for the intended account and remains the owner's action. Video production is explicitly stopped; static repository assets do not resume it.


## Readable receipts without breaking scripts — 2026-12-21 UTC

Use terminal-aware output instead of replacing JSON everywhere: existing pipelines retain machine-readable stdout, while terminal users see the completed artifact inventory, runtime and source-reported credits. Offer explicit --json/--human and --sample. Keep all checkmarks after atomic publication so a failed staged render cannot claim a written deliverable. Axis display changes do not round underlying observations. Product corrections were authorized by the owner after REVIEW-CLAUDE-v1; the v2 film still follows the separate storyboard gate.
