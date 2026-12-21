# Synthetic research packs

All included market observations and Treasury-shaped fixture values are independently invented. They are schema examples, not current prices, issuer disclosures or captured government series. The evaluation clock is fixed at 2026-01-05T12:00:00Z; actual generation times remain truthful.

- [Research Light report](research-light/report.html), [editable PowerPoint](research-light/presentation.pptx) and [PNG figure](research-light/snapshot.png).
- [Print Mono report](print-mono/report.html), [editable PowerPoint](print-mono/presentation.pptx) and [SVG figure](print-mono/snapshot.svg).
- [Missing/stale scenario](missing-stale/report.html): an old USDT quote, absent USDC and missing Dai price, while zero Dai trading volume remains zero.

Open the HTML report locally and keep its companion files together. These are working examples of the three original output templates and the two themes; PPTX text, tables and chart data can be edited in a compatible application. A PNG is static. Article drafts contain empty interpretation sections until an author supplies commentary.

The default example includes all ten reviewed assets. Use --symbols to select a smaller set; all output formats preserve the same order. Regenerate after setup:

```bash
python run.py --mode fixture --theme research-light --output out/research-light
python run.py --mode fixture --theme print-mono --output out/print-mono
python run.py --mode fixture --scenario missing-stale --output out/missing-stale
```

The degraded scenario intentionally exits 2 after writing its partial pack. Existing output folders are preserved; choose a fresh path for another run. Live output belongs under the ignored `out/` directory and is not included in these examples. Original code, templates and synthetic examples use the repository's MIT license; real provider data does not inherit that license.
