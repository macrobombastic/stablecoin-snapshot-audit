# Research basis and remaining customer questions

Status: public-source investigation and locally implemented experiment, 2026-12-20 UTC. No private client information or internal methodology is included.

## The selected job

Prepare a descriptive stablecoin brief and reuse its observations across a report, presentation and article. The exact user cadence, willingness to adopt, bank installation constraints and value of this selected-snapshot question remain unvalidated. Implementation authorization is not market-fit evidence.

The [workflow findings](workflow-findings.md) inspect report/slide/data publication patterns at the Bank of England and BIS, Quarto presentation templates and primary layout issues, and open-source analytics/export alternatives. [Workflow evidence](workflow-evidence.csv) retains dates, independence groups, contrary evidence and review limits. No buyer interview, survey result or measured time saving is invented.

## Closest alternatives

For the separate pre-publication review of folder structure, README organization and visual assets, see the [six-repository comparison](repository-presentation-2026-12-21.md) and its [evidence ledger](repository-presentation-evidence.csv). That review addresses presentation and navigation, not product demand.

- [Official CoinMarketCap CLI](https://github.com/OpenCMC/CoinMarketCap-CLI): general API/agent and export workflows already exist.
- [PegScope](https://github.com/wesleyhawes/pegscope-cmc-hackathon): the same three assets, CoinMarketCap quotes, synthetic replay and timestamp guards are close prior art.
- [Pharos](https://github.com/TokenBrice/pharos-watch): broader stablecoin monitoring/freshness workflows.
- [open-defi-data](https://github.com/ConorsCode/open-defi-data): normalized export patterns.
- [Stablecoin/Treasury research](https://github.com/Guannings/stablecoin-treasury-bill-yields): preprocessing a real research input pattern, without verification of the econometric claims or actual user adoption.
- [Quarto](https://quarto.org/docs/presentations/powerpoint.html): reusable report/presentation authoring already solves generic multi-format export.

Review depth was selected READMEs/source and issue discussions, not execution of these alternatives. Quality flags, offline fixtures and slide exports alone are not new capabilities. Adapt or contribute upstream if a maintained recipe already meets the user's actual job.

## Source feasibility

The initial [source evidence](source-evidence.csv) records a narrow public keyless quote probe and Treasury XML/CSV field checks. Later authorized keyed v3 quotes and the selected Treasury feed succeeded; see [executed validation](../icm/VALIDATION.md). These observations establish the tested operations at their recorded times, not every endpoint, plan or future availability.

An early unsupported map filter returned an unfiltered response and was excluded as identity proof. The runtime therefore requests fixed IDs directly and validates the returned identities. The actual keyed endpoint returned success as string `"0"`; the runtime also accepts integer zero used in the fixtures. It does not interpret other values as success.

The data contract remains a latest snapshot, not a historical panel. Treasury field `ROUND_B1_YIELD_13WK_2` is the annualized coupon-equivalent yield for the 13-week bill. Its observation date remains separate from quote UTC timestamps and actual receipt times. FRED and DefiLlama are not required by this recipe.

## Next customer test

With future authorized participation, observe a target analyst's recent equivalent task using public/sanitized materials. Test whether they can reuse a figure, edit slide content, trace a value and identify stale/missing data. Establish who generates fresh observations and which period/universe is actually required. Record the baseline workflow before claiming savings.

Reject or redirect if the snapshot is not useful, artifacts need manual rebuilding, a maintained alternative already covers the contract, or the real task requires unsupported history/integration. No outreach or publication was performed as part of this local build.
