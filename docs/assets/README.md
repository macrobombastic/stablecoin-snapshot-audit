# Repository visual assets

These are static repository/documentation assets. Video production is maintained separately from these repository assets. No external branding, simulated application capability or live market capture is included.

| Asset | Purpose | Source |
| --- | --- | --- |
| [output-overview.png](output-overview.png) | README overview, 1440 × 930 | [HTML layout](output-overview.html), actual report screenshot, source-labeled synthetic figure and rendered first slide. |
| [social-preview.png](social-preview.png) | GitHub link preview, 1280 × 640 | Built-in image_gen edit using the [stored prompt](social-preview.prompt.txt) and seven [synthetic observations](social-preview-data.json); companion [HTML layout](social-preview.html) and exact [SVG chart](social-preview-chart.svg). |
| [slide-preview.png](slide-preview.png) | First-slide preview used in the overview | The included [PowerPoint](../../examples/research-light/presentation.pptx), exported to PDF with LibreOffice and rasterized. |

## Data and provenance

The baseline [manifest](../../examples/research-light/manifest.json) identifies the synthetic run shared by the report, chart and slides. Fixture evaluation is frozen at 2026-01-05T12:00:00Z; actual generation times remain truthful. The [asset manifest](manifest.json) records input/output fingerprints, dimensions and per-asset generation details. The cover's seven labels and signed values match the fixture; it is an illustrative marketing graphic rather than a replacement for the exact exported research figure. The tool still defaults to ten assets; the cover displays a seven-asset subset, not a market-cap ranking.

Report/overview colors remain paper #F6F7FA, navy #14253D, cobalt #2459D3, teal #147D76 and muted text #53627A. The revised cover specifies an obsidian-to-periwinkle gradient (#070912, #0B0F22, #26346E, #5A6FD6), white primary text, cool-grey #C7D2EE secondary text and #1E40FF chart bars. Its companion HTML/SVG encodes these exact color values; the AI-edited raster interprets that palette. Opaque backgrounds preserve contrast in light/dark mode. Text equivalents and artifact links remain available.

## Refresh procedure

1. Regenerate the synthetic example packs using tools/build_examples.py after setup. Never substitute live output into public examples.
2. Open each local report in a browser and capture its initial desktop viewport at 1440 × 1000 into the matching examples/previews/ PNG. Capture actual output without changing values or removing data warnings.
3. Export the baseline PPTX to PDF in LibreOffice, then rasterize the first page as slide-preview.png. This is a reader-rendered preview, not proof of Microsoft PowerPoint UI editing.
4. Open output-overview.html locally and capture at 1440 × 930, device scale 1. The revised social cover uses the built-in image_gen edit and stored prompt, referencing the original cover retained in the v0.2.0 Git tag. Its native 1774 × 887 result was resized proportionally with macOS sips to exactly 1280 × 640. Verify all seven labels/values and the negative/zero direction before use. The companion HTML/SVG provides a deterministic implementation of the requested layout and exact chart geometry; its browser rendering is not claimed to be pixel-identical to the AI-edited cover. Recheck dimensions, file size and manifest fingerprints.

The present captures used Chrome 159.0.8154.113 and LibreOffice 26.8.3.1. The source HTML layouts and image inputs are checked in; browser/editor rendering tools are optional maintainer tools, not runtime dependencies of the CLI.

## Activate the GitHub social preview

Committing a social-preview file does not configure GitHub's link preview. After creating the intended repository, its owner uploads social-preview.png under Settings → Social preview. GitHub recommends 1280 × 640 for best display and a PNG/JPG/GIF below 1 MB. See the [official instructions](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview). This upload has not been performed.
