# Repository visual assets

These are static repository/documentation assets. Video production remains stopped. No external branding, simulated application capability or live market capture is included.

| Asset | Purpose | Source |
| --- | --- | --- |
| [output-overview.png](output-overview.png) | README overview, 1440 × 930 | [HTML layout](output-overview.html), actual report screenshot, source-labeled synthetic figure and rendered first slide. |
| [social-preview.png](social-preview.png) | GitHub link preview, 1280 × 640 | [HTML layout](social-preview.html) and the actual synthetic figure. |
| [slide-preview.png](slide-preview.png) | First-slide preview used in the overview | The included [PowerPoint](../../examples/research-light/presentation.pptx), exported to PDF with LibreOffice and rasterized. |

## Data and provenance

The baseline [manifest](../../examples/research-light/manifest.json) identifies the synthetic run shared by the report, chart and slides. Fixture evaluation is frozen at 2026-01-05T12:00:00Z; actual generation times remain truthful. The [asset manifest](manifest.json) records input/output fingerprints and dimensions. No numeric labels were altered when preparing the images.

The original palette uses paper #F6F7FA, navy #14253D, cobalt #2459D3, teal #147D76 and muted text #53627A. Solid backgrounds preserve contrast when images are displayed in GitHub light or dark mode. Text equivalents and direct artifact links remain in the README; miniature chart labels are not the only way to read a number.

## Refresh procedure

1. Regenerate the synthetic example packs using tools/build_examples.py after setup. Never substitute live output into public examples.
2. Open each local report in a browser and capture its initial desktop viewport at 1440 × 1000 into the matching examples/previews/ PNG. Capture actual output without changing values or removing data warnings.
3. Export the baseline PPTX to PDF in LibreOffice, then rasterize the first page as slide-preview.png. This is a reader-rendered preview, not proof of Microsoft PowerPoint UI editing.
4. Open output-overview.html locally and capture at 1440 × 930, device scale 1. Open social-preview.html and capture at 1280 × 640, device scale 1. Wait for images/fonts to load. Recheck synthetic labels, legibility, file size and input/output fingerprints in manifest.json.

The present captures used Chrome 159.0.8154.113 and LibreOffice 26.8.3.1. The source HTML layouts and image inputs are checked in; browser/editor rendering tools are optional maintainer tools, not runtime dependencies of the CLI.

## Activate the GitHub social preview

Committing a social-preview file does not configure GitHub's link preview. After creating the intended repository, its owner uploads social-preview.png under Settings → Social preview. GitHub recommends 1280 × 640 for best display and a PNG/JPG/GIF below 1 MB. See the [official instructions](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview). This upload has not been performed.
