# Product experience and story — question to presentation

Status: authorized and implemented local v1, 2026-12-20 UTC. The research pack generates a report, editable slides, an article draft and data/figure exports. See [validation](icm/VALIDATION.md) for exercised behavior; customer fit and external publication remain separate.

## The product in one sentence

Turn one bounded research question into a source-backed brief, editable slides and reusable figures, with a place for the analyst's interpretation.

## Intended user and task

The primary consuming experience should suit a research/strategy analyst preparing a bank research note, presentation or article. Their job spans analysis, checking, writing and presentation. The initial data recipe remains a descriptive stablecoin snapshot; whether that question is valuable enough for a bank is unvalidated. See the [customer-workflow investigation](research/workflow-findings.md) for primary evidence and its limits.

## The whole journey

1. **Define:** name the audience, question, required observations and intended deliverable. For this recipe, accept only the fixed snapshot question; do not promise arbitrary research from a prompt.
2. **Check coverage:** establish whether the public API and eligible free sources can answer it. A trend question needs comparative observations, not a rewritten snapshot title.
3. **Analyze:** collect one run, validate identities/units/times, preserve missing data and compute supported descriptive results.
4. **Review and write:** inspect the evidence, then add the analyst's interpretation. Generated factual text references its inputs; unsupported explanations stay absent.
5. **Present or publish:** use the same research pack to prepare the executive brief, meeting slides or article draft. Edit and review the deliverable before external use.

The [new workflow whiteboard](whiteboards/04-research-to-presentation.png) illustrates this revised proposal. It supersedes the earlier collect/check/export boards for the overall product story; the earlier worked example remains useful for interpreting units.

## Recommended analyst experience

1. Open a generated `report.html` in a browser. Reading it requires no GitHub account, Python installation or API key. It is the entry point to the dated research pack.
2. Read the snapshot date and the sample/live label, then the selected-asset table. Plain-language labels identify missing or outdated observations; individual source times remain visible.
3. Choose the next task: open `presentation.pptx` for a meeting, use `article.md` and PNG/SVG figures for writing, or open `snapshot.csv` in Excel. These outputs are generated together; selecting a link does not refetch the market.
4. Edit commentary and presentation text in the familiar destination application. Essential sources, dates and warnings are visible. Original generated content remains labeled draft, with analyst interpretation initially empty.
5. Open methodology details when needed. A source link and field definitions remain available from the report and reused figures.

The first screen should answer: What am I looking at? When were these numbers observed? What needs checking? Where can I obtain the data? The default view should contain the run identity/date, the asset table, visible data warnings and an export link. Separately dated Treasury context belongs in a supporting section. Do not label data completeness as an investment-risk assessment.

Distribute the artifact folder together so relative export links work. Source-data sharing remains subject to applicable terms; a public demo uses synthetic fixtures. A read-only local report provides inspection and export, not live-refresh controls or an embedded PowerPoint editor. Manual edits outside the tool do not update the data or other formats.

## Prebuilt templates

The [templates](templates/README.md) define an executive brief, a five-slide meeting brief and an article draft. Two original themes, Research Light and Print Mono, keep the design small. Working [synthetic examples](../examples/README.md) accompany the runtime renderers; layout documents explain their intended content and limits.

The PPTX contract calls for editable text, tables and one native chart with embedded data. A PNG is a separate static figure for easy insertion into an existing deck. No paid presentation service, bank-specific branding or automatic company-template import is required.

## Who generates the report?

A technical user initially downloads the open-source tool, runs its fixture example or configures a CoinMarketCap API key locally, then generates a dated output folder. That person may be the analyst's technical colleague. All acquisition remains in Python; the browser reads the generated document and never receives the API key or makes authenticated provider requests.

This explicitly separates producing the research artifact from consuming it. After technical setup, local demo/live launchers generate a pack and open the browser report. They do not remove Python installation or organizational deployment constraints. If discovery requires a fully managed nontechnical data-refresh interface, define that scope from the actual workflow; the static report does not supply it.

## Dune as a reference

The [Dune Data Hub](https://dune.com/docs/web-app/overview) documents SQL querying, visualizations and dashboards. That is a useful reference for making analytical results inspectable. Our current proposal is a fixed research recipe with local artifacts. A visual report can borrow the readability of an analytical page while keeping its own source definitions, data and workflow.

An SQL editor, hosted workspaces, public dashboard links and background refresh would require a separately defined product scope. They are not implied by the local-report option.

## Folder structure and the interface have different jobs

The parent workspace's AGENTS, research, knowledge and ICM files help the agent and owner build consistently across projects. The product's source/examples/tests organize its implementation and reproducibility. Generated output folders keep run artifacts together.

An analyst opening the report should not have to understand that architecture. Their path is open → inspect → use in Excel. The producer's path is configure → run → provide the dated output folder. The folder structure supports both paths; it is not the experience being marketed.

## Storytelling

**Situation:** An analyst prepares a stablecoin research note. The inputs have different sources, observation times and definitions. Exporting a number does not make those properties visible automatically.

**Action:** Use a declared research recipe to produce a checked evidence pack. Review its descriptive observations, add the interpretation and reuse the supported figures across the chosen report, article and presentation.

**Result:** Prepare the deliverable using one underlying set of numbers, definitions and source dates. Whether this removes meaningful copying, checking or slide preparation is the adoption hypothesis to test, not a proven savings claim.

The central question is: “Which stablecoin observations can I use in this research snapshot, and what needs checking?” A proposed article/demo can follow one missing or stale observation from the input to its visible warning and exported record.

## Why include the Treasury rate?

It belongs only where the research question needs separately dated short-term U.S. rate context. It does not explain the token's price by itself or turn a price deviation into yield. If it is merely an extra number on the page, remove it from the central story or keep it as optional context after explicitly updating scope.

The strongest narrative is the inspectable research artifact. Source correctness and a clear user task matter more than the number of metrics displayed.

## Proposed usability check

Give an intended user a synthetic pack with no repository walkthrough. Ask them to identify the observation date, find a deliberately stale quote, reuse one figure, change a slide title and trace a slide value to the CSV/source. Observe which objects need editing and which formats they actually use. Compare against a recent equivalent task and record baseline time before claiming savings. Separately establish who would generate a fresh report in the user's actual workflow. The [investigation](research/workflow-findings.md) contains the interview prompts and rejection criteria; no customer session has occurred.

## Next design decision

Test whether the bounded research question itself is useful and whether the exported artifacts replace actual reporting work. Local implementation is complete and verified within its recorded limits; fresh live generation still has a technical setup step. Managed nontechnical refresh, customer adoption and external publication remain unresolved. No hosted service or automatic publishing was introduced.
