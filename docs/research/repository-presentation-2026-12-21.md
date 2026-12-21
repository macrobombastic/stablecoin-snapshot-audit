# Repository structure and presentation review

Reviewed on 2026-12-21 UTC, before external publication. Scope: six public repositories' root layouts and READMEs. Canton Network, Uniswap and Chainlink provide protocol references; DefiLlama and CCXT add crypto developer/data workflow references. Selection is based on relevance and established ecosystems, not a numerical reputation ranking.

## Primary observations

| Repository | Structure and README | Visual approach | Adaptation for this tool |
| --- | --- | --- | --- |
| [Canton / Splice](https://github.com/canton-network/splice) | Domain-separated monorepo; very short README routing to development, testing and troubleshooting. | No embedded image or badge in the inspected README. | Keep an entry page focused; move specialist detail into guides. |
| [Canton application quickstart](https://github.com/digital-asset/cn-quickstart) | quickstart/ and sdk/; commands, version compatibility, docs routes and topology. | A topology diagram and a debugging screenshot. | Explain the runnable path and how the parts connect. |
| [Uniswap v4 Core](https://github.com/Uniswap/v4-core) | src/, test/, docs/; purpose, architecture, folder map and usage. | Two real workflow badges. | Expose source/test boundaries; tie status claims to actual checks. |
| [Chainlink](https://github.com/smartcontractkit/chainlink) | Core, tools, tests and docs separated; purpose and navigation before deeper build guidance. | Centered logo and several status/navigation badges. | Consistent identity and useful navigation without copying another project's brand. |
| [DefiLlama dimension adapters](https://github.com/DefiLlama/dimension-adapters) | Metric-specific folders and shared helpers; a brief README with concrete install/test commands. | No embedded image or badge in the inspected README. | Show a working command early and keep folder responsibilities clear. |
| [CCXT](https://github.com/ccxt/ccxt) | Examples, docs and multiple language packages; section navigation and installation routes. | Many badges, sponsor/product banners and exchange imagery. | Surface examples and use navigation; avoid its promotion density and monorepo scale. |

The [evidence ledger](repository-presentation-evidence.csv) records observation times, exact README blob hashes and commit permalinks. Root listings were observed from each repository's default branch at inspection time. Third-party source captures and reference screenshots remain in the parent workspace's ignored cache; their logos and screenshots are not redistributed as this project's artwork.

## Visual inspection and limits

Browser-rendered GitHub READMEs were inspected for Canton application quickstart, Uniswap and Chainlink at a 1440 × 1100 desktop viewport. For the other three, the review covered root listings and README source, including image references; no browser-render inspection is claimed. Badge state is time-dependent and was not treated as enduring evidence.

The references vary considerably. Their reusable pattern is clear purpose, actionable entry points, discoverable examples and separated detail. A polished repository does not require decorative artwork or a large badge collection. The projects' implementations, security properties and installation flows were not audited or executed. This review does not validate customer demand or prove bank suitability.

## Applied decisions

1. Keep the existing single-tool layout: src/, tests/, examples/, scripts/, tools/ and docs/. Retain the required ICM specification/architecture/tasks/decisions under docs/icm/. No protocol monorepo or service stack is introduced.
2. Use a concise value statement and navigation near the top of the README. Preserve the problem → demo → quickstart → output → methodology → official API sequence. Move advanced commands into [Usage](../USAGE.md) and detailed measurement rules into [Methodology](../METHODOLOGY.md).
3. Lead with [actual synthetic outputs](../assets/output-overview.png): report, source-labeled figure and a slide rendered from the included PPTX. Keep synthetic labels readable. Link to actual Markdown, CSV and PPTX artifacts.
4. Use only two static fact badges initially: Python requirement and code license. Do not display a remote CI success, published release, contributor count, institutional certification or adoption claim that has not been established.
5. Prepare a separate [1280 × 640 social preview](../assets/social-preview.png), with original typography/colors and an actual synthetic figure. Setting it as the repository's social preview requires an explicit upload in GitHub Settings; committing the file alone does not configure it. [GitHub's guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview) recommends this size and a file below 1 MB.
6. Keep Diogo Campos as the sole named author/maintainer. Add reproducible feedback templates without a contributor roster or borrowed acknowledgments. GitHub's contributor graph reflects actual commits.

Video production remains stopped at the owner's request. These are static repository/documentation assets, not a new video, animation or hosted application. No repository, release or account post was published during this review.
