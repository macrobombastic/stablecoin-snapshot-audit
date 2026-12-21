# A research snapshot you can present — 40-second proposal

Status: stopped at the owner's request. This document is a retained, inactive draft, not a finished MP4. Do not capture, animate or render a video unless the owner explicitly resumes the work. Diogo Campos will publish the repository and account posts. No exact Google Sheets reference video was supplied; the [visual direction](STYLE.md) records that limit.

**This video tells analysts and developers that one source-backed stablecoin snapshot can become a research brief, editable meeting slides and reusable spreadsheet data.**

The result lands before the command. A single actual synthetic baseline run supplies the report, CSV and PPTX shots. A deliberately degraded fixture is a separate, clearly labeled example. Live mode's one-batch behavior is supported by validation; an offline command must never be shown as if it made a live API request.

## Three possible films

1. **Recommended — snapshot to meeting:** open with the brief and slide, show one command briefly, follow the same values through report/CSV/PPTX, then show a visible data issue and the reproduction CTA. This matches the analyst's whole deliverable workflow.
2. **Developer loop:** lead with symbol selection, one API batch and the verifiable artifact bundle. Appropriate for a later integration audience; less direct for nontechnical analysts.
3. **Data-check case:** lead with an absent quote and show how it stays missing across chart, slide and CSV. Useful as a follow-up focused on methodology, rather than trying to explain the entire launch.

Choose option 1 for the first proof. Its demo-loop structure comes from the existing implemented workflow, not an invented platform capability. Seven short shots fit the requested 35–45 second range without filling the film with configuration.

## Recommended cut

| Time | Beat | On screen | Exact English overlay | Why |
| --- | --- | --- | --- | --- |
| 00–04 | Outcome hook | Real report and real presentation beside one another; highlight the same asset. | **One snapshot. Ready to present.** | The viewer sees the useful result immediately. |
| 04–09 | Reproduce | Actual terminal fixture command; reveal the completed output, with reading pauses. | **Run the sample. No key needed.** | Establishes that the result can be reproduced. |
| 09–16 | Inspect the brief | Actual browser report; crop the selected assets, quote time and export actions. | **Ten assets. Sources and dates included.** | Shows what the analyst can inspect before reuse. |
| 16–22 | Reuse the data | Actual snapshot.csv, with a readable crop of asset, price, deviation, timestamp and quality columns. | **Continue in your spreadsheet.** | Proves portability beyond a single visual page. |
| 22–29 | Prepare the meeting | Actual PPTX: five-slide overview, then a real title edit in a compatible editor. Do not alter market values. | **Five slides. Editable text and charts.** | Makes the meeting deliverable tangible. |
| 29–34 | Preserve data issues | Explicit switch to the missing/stale fixture; show a stale quote and an absent value. | **Missing stays missing. Stale stays visible.** | Gives a concrete reason to trust the handling without claiming financial certification. |
| 34–40 | Reproduce / source | Clean end card with repository path, version and data-source attribution. | **Open source. Try the offline sample.** | Gives one clear next action. |

The end card carries `github.com/macrobombastic/stablecoin-snapshot-audit`, `v0.2.0` and `Powered by the CoinMarketCap API`. The main X post points to the first reply for the link and commands. The LinkedIn post carries the repository link directly.

## What the camera proves

- The brief, exported data and slides are actual outputs, with a common run identity.
- The sample requires no key; the persistent badge says **Synthetic offline demo**.
- The presentation contains native editable objects. A real editor action is needed before the final cut claims to show an edit; a static screenshot cannot substitute for that proof.
- A deliberately absent quote stays blank rather than becoming zero. The degraded shot explicitly says **Missing/stale fixture** and is not presented as an observed provider incident.
- Real source/time/unit notes remain readable when zoomed into a number or chart.

The product supports article drafts and PNG/SVG exports too. Leave those in the repository/post rather than adding every output to this first film. Seven clear shots are more useful than a twelve-file inventory.

## Capture command

Use a unique folder and the default ten-asset fixture for the baseline:

```bash
uv run --frozen python run.py --mode fixture --output out/launch-baseline --open
```

Capture the HTML, CSV and PPTX from that one folder. For the separate quality shot:

```bash
uv run --frozen python run.py --mode fixture --scenario missing-stale --output out/launch-missing-stale
```

The second command intentionally writes a partial pack and exits 2. Capture actual execution time if shown; do not replace it with an invented timer. Playback may include reading pauses and edited cuts, labeled as a demonstration.

## Production and review boundary

This pass prepares the storyboard, real output references and palette. It does not claim that a 40-second product film, native PowerPoint UI edit, soundtrack or account upload already exists. Before final rendering, confirm the shots against the asset inventory and the working editor. The completed cut should be 35–45 seconds, legible with sound off, and use only synthetic public examples with sole-owner credits.
