# Research pack templates — design blueprints

Status: layout specifications implemented in local v1, 2026-12-20 UTC. These Markdown files describe the layouts. Working [synthetic HTML/PPTX examples](../../examples/README.md) and runtime renderers accompany them; interpretation still requires an author.

## Three deliverables from one reviewed research pack

| Template | Audience and job | Proposed artifact | Blueprint |
| --- | --- | --- | --- |
| Executive brief | A reader needs the question, observations and caveats quickly. | One-page-style HTML summary; Markdown source. | [Executive brief](executive-brief.md) |
| Meeting brief | An analyst needs to explain the observations and answer source questions. | Five-slide PPTX with editable text/tables and one native chart. | [Meeting brief](meeting-brief.md) |
| Article brief | An author needs an evidence-backed starting point for publication. | Markdown draft with PNG/SVG figures and source notes. | [Article brief](article-brief.md) |

Each template uses the same user-selected asset universe, run, observations, quality checks and figure data. It changes the structure for the reader, not the underlying calculation. A separate chart export can be placed into an existing company presentation without adopting the generated deck.

## Shared design tokens in v1

Two restrained themes: **Research Light** (white background, dark text, blue chart accent) and **Print Mono** (white background, black/gray marks with labels/patterns). Use widely available fonts with fallbacks; verify actual rendering before release. PPTX uses 16:9 slides. Figure exports include a 1600 × 900 PNG and a scalable SVG; chart content must fit without clipping source notes.

These themes are original generic layouts. They are not official CoinMarketCap or bank brand assets. Arbitrary company-deck import, automatic brand matching and perfect cross-application rendering are outside v1. A later custom theme needs an explicit compatibility contract and public/sanitized inputs.

## Context that must travel with an exported object

- Clear title, measure, units, asset universe and observation window.
- Run ID, generation time in ISO 8601 UTC, source attribution and actual source observation dates/times.
- Visible synthetic/live and draft labels; missing/stale issues must remain legible when the figure is reused alone.
- Figure/claim identifiers linking back to the data and methodology. Never rely solely on speaker notes for essential attribution.

PPTX text/tables are editable; its native chart uses embedded numeric data from the same run. PNG is static; SVG editability depends on the consuming application. Edits after export create a user-modified artifact and do not update the source dataset or other formats automatically.
