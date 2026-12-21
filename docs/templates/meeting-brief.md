# Meeting brief — five-slide blueprint

Status: layout contract implemented in the native PPTX renderer. See the [editable synthetic deck](../../examples/research-light/presentation.pptx) and [validation](../icm/VALIDATION.md). This document describes the layout rather than containing the binary presentation.

| Slide | Purpose | Content and editing contract |
| --- | --- | --- |
| 1 — Question and scope | Explain what this snapshot can answer. | Editable title, universe, date/mode, question and one-snapshot limitation. |
| 2 — Observations | Show the market fields without hiding data problems. | Editable selected-asset table (one to ten rows), USD price, supply/volume/market-cap units, source times and quality labels. |
| 3 — Price reference | Explain deviations at the observed time. | One native editable category chart from the shared figure data; USD 1 reference definition and visible missing/stale labels. No historical line or yield comparison. |
| 4 — Interpretation and open questions | Give the analyst a place to make the argument. | Verified descriptive statements separated from an explicit empty analyst-commentary placeholder. Treasury context is a separately labeled supporting box when relevant. |
| 5 — Sources and limitations | Help the presenter answer “where did this come from?” | Source URLs, run ID, method/rounding, timing limits and unresolved issues. Speaker notes may add detail but cannot replace visible essential source labels. |

Keep text and tables editable. The chart must expose its embedded data in a compatible PowerPoint reader; do not claim editability for a screenshot. Allow a static PNG as an explicitly labeled alternative for users inserting figures into their own deck. Neither option implies data-refresh links to Excel or the API.

All slides carry draft and synthetic/live markers and a compact run/source/date footer. If notes or warnings overflow, add space or shorten nonessential prose; never silently drop evidence or shrink text below the agreed readable size. Opening, editing and saving the deck in a target application is a release check, not an accomplished result.
