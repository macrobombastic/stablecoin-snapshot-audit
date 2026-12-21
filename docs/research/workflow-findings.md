# Research to presentation — customer workflow investigation

Status: public evidence review, 2026-12-20 UTC. Historical research record retained after local implementation approval; current execution results are in ../icm/VALIDATION.md. No customer interviews, private account inspection, outreach or product execution. This extends the [stablecoin investigation](README.md).

## The job to investigate

A research analyst needs to answer a defined question and defend the answer in a meeting or publication. Collecting data is one step. The proposed job includes choosing the question, checking coverage, analyzing observations, writing the interpretation, reviewing it, preparing charts and producing the deliverable.

The owner's requirement is an easy consuming experience for bank users, including presentations and articles. The first target persona is a research/strategy analyst preparing a descriptive stablecoin brief. A bank treasury operator, portfolio manager and content marketer may have different tasks; do not treat them as one validated segment.

## What we observed

| Evidence | What it supports | Boundary |
| --- | --- | --- |
| Bank of England Financial Stability Reports for [December 2023](https://www.bankofengland.co.uk/financial-stability-report/2023/december-2023) and [July 2026](https://www.bankofengland.co.uk/financial-stability-report/2026/july-2026) offer a report and a chart-slides/data download. | One institutional publication is distributed in several reusable forms. | Publication-page links inspected; archive contents not inspected. Two releases from one publisher are one evidence group, not two customers. |
| [BIS Quarterly Review, December 2025](https://www.bis.org/publ/qtrpdf/r_qt2512.htm) links its full report, graph data and a media briefing. | Narrative, figures and supporting data are complementary deliverables. | Does not establish internal production cost or demand for this tool. Data archive not opened. |
| [Quarto PowerPoint documentation](https://quarto.org/docs/presentations/powerpoint.html) supports reusable layouts and speaker notes. | Code-to-presentation and template reuse are established capabilities. | Generic multi-format generation is already solved; no novelty claim. |
| [Quarto issue 8312](https://github.com/quarto-dev/quarto-cli/issues/8312) and comments describe company-template import and repair problems; open at inspection. | Corporate-template compatibility is a concrete reported friction. | Reproduction was not executed. Several comments concern the same thread, not independent buying signals. |
| [Quarto issue 7525](https://github.com/quarto-dev/quarto-cli/issues/7525) reports unexpected table/chart slide breaks; closed in 2023. | Layout behavior must be tested with real generated content. | Historical closed support request; not evidence of an unresolved current defect. |
| [QuantStats README](https://github.com/ranaroussi/quantstats) documents analytics, batch plots and HTML tear sheets. | Domain-focused analysis packs have existing open-source prior art. | Portfolio performance is a different task. README only; not executed or adopted as a data source. |
| [python-pptx](https://python-pptx.readthedocs.io/en/latest/) documents programmatic slides; its [charts guide](https://python-pptx.readthedocs.io/en/latest/user/charts.html) documents native chart data. [Matplotlib](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html) documents PNG/SVG exports. | A local open-source export path is plausible, without a paid presentation API. | Actual package versions, template behavior, installation and visual rendering still need implementation verification. |

Commercial [think-cell materials](https://www.think-cell.com/en/product/financial-planning-and-analysis) also position linked Excel/PowerPoint reporting as a workflow. This is vendor positioning, not independently measured savings, and not an eligible product dependency. No commercial add-in or service is required by the proposal.

## Product implications — hypotheses to test

1. The valuable outcome may be a defensible research pack that can be reused across a report, slides and an article. A CSV alone leaves authoring and presentation work unresolved.
2. Editability matters: editable slide titles, commentary and tables are a concrete requirement to test. Native charts may help; a PNG remains a static image even when placed in a PPTX.
3. Keep source/time/unit notes visible on extracted charts. An export that loses its context creates additional checking work.
4. Prebuilt templates should describe real deliverables: an executive summary, a short meeting presentation and an article draft. Color variants alone do not address separate tasks.
5. A single research run must supply all formats. Generating each output with fresh API calls could create conflicting numbers.
6. Human interpretation belongs explicitly in the process. The software can describe supported observations and flag gaps; it cannot manufacture reasons, recommendations or an internal approval.

These implications are design recommendations. No bank has validated this exact recipe, its cadence, required assets, template preference or willingness to install it.

## Scope correction for the selected topic

The existing three-asset latest-quote proposal supports a dated descriptive snapshot. It cannot answer weekly growth, historical depeg duration, payments adoption, reserves or causal relationships. Templates must not turn a snapshot into a weekly trend report by changing its title.

The initial question can be: **What do the available observations show for these three stablecoins at this snapshot, and what needs checking before reuse?** It remains a limited demonstration, not an asserted high-value bank use case. If the intended client needs a weekly development brief, hold the live-product claim until history, coverage, entitlements and the actual question are established.

Treasury context is supporting material with its own date and units. Do not use it to imply stablecoin yield, reserve income or a causal explanation.

## Validation before expanding the product

Prepare one clearly synthetic example in the proposed formats. In an authorized future session, observe a target analyst completing a recent equivalent task; request a public or sanitized example only. No private client material belongs in this workspace.

Ask about the last report rather than hypothetical feature preferences:

- Who was the audience, what question did it answer, and what decision or discussion followed?
- Which steps used Excel, a report editor or PowerPoint? Where did copying, checking or reformatting recur?
- Which objects must remain editable: text, chart values, axes, tables, theme? Would a PNG actually suffice?
- Who updates data and who reviews the interpretation? What happens when a number changes late?
- Which assets, observation window and comparisons are essential? Is a current snapshot useful at all?
- Can the user install a local tool, or must results arrive through an existing workflow?

Observe whether the person can reuse a chart, change a slide title, trace a number to its source and find a missing/stale observation. Compare with their existing process. Record blockers and baseline time; do not invent a savings target before seeing the task.

Reject or redirect if the snapshot is not useful, a maintained recipe already covers the job, all artifacts must be rebuilt manually, or adoption requires an integration outside the bounded scope. Documentation and an upstream recipe may suffice.

## Proposed response to the owner

The investigation recommended question → evidence → analysis → human review → report/slides/article, with one bounded recipe reused across specific templates. The owner subsequently authorized local implementation of that proposal. The [product story](../PRODUCT_STORY.md), [templates](../templates/README.md) and [validation](../icm/VALIDATION.md) now describe its executed local v1. The underlying customer-demand hypotheses remain unvalidated.
