# Publish under macrobombastic

Publication owner and sole named code author/maintainer: **Diogo Campos (@macrobombastic)**. The owner explicitly authorized public GitHub publication on 2026-12-21 UTC. These instructions describe the process; the [publication record](../icm/PUBLICATION.md) distinguishes actual remote verification from preparation.

## Repository boundary

Publish only the standalone `stablecoin-snapshot-audit` project, not the parent API-research workspace. Expected source layout:

```text
stablecoin-snapshot-audit/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── AGENTS.md
├── pyproject.toml
├── uv.lock
├── requirements.lock
├── run.py
├── Makefile
├── .env.example
├── .gitignore
├── .github/
│   ├── CODEOWNERS
│   ├── ISSUE_TEMPLATE/
│   └── workflows/checks.yml
├── src/stablecoin_snapshot/
├── scripts/
├── examples/
├── tests/
├── tools/
└── docs/
```

Keep `out/`, `dist/`, `.env`, `.venv/` and release archive types out of Git. MP4/ZIP/wheel/source archives belong in the release assets rather than the repository root. The checked-in screenshots, synthetic examples and documentation support immediate inspection. [GitHub's release documentation](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases) describes tags, notes and downloadable assets.

## Authorship and ownership

The MIT copyright, Python package author and generated PowerPoint creator/editor are Diogo Campos. CODEOWNERS lists only `@macrobombastic`. There is no added contributor roster or co-author attribution.

GitHub's contributor graph depends on the actual commit history, not on the README or CODEOWNERS. Before the owner's first commit, check the author/committer identity configured in their Git client and use their verified GitHub identity. No Git identity, email address, commit or co-author trailer was invented during preparation. Third-party license notices and source citations remain intact; citing a library or API does not make its author a contributor to this tool.

## First release

Suggested GitHub description:

> One CoinMarketCap API call to an HTML research brief, editable slides, charts and auditable CSV/JSON.

Suggested topics: `coinmarketcap-api`, `stablecoins`, `research`, `python`, `data-provenance`, `powerpoint`, `open-source`.

Publish source first, confirm CI and the fixture command, then tag **v0.2.0**. Use the [release notes](RELEASE_NOTES.md). Attach the source ZIP, wheel and source distribution from ignored dist/ if useful. Video production is stopped at the owner's request; no video is required by this release sequence.

Before creating or pushing a repository, select the intended GitHub connection and verify its authenticated login is `macrobombastic`. Confirm the commit author/committer separately. A configured remote URL or public profile page is not authentication proof. With multiple connected accounts, a default profile response identifies only the connection used for that call; it does not establish that another account is disconnected. Verify account selection before requesting another authentication.

## GitHub presentation settings

Use the [repository presentation review](../research/repository-presentation-2026-12-21.md) for the comparison with Canton, Uniswap, Chainlink and crypto tooling. The README now links directly to the fixture, sample outputs, usage and methodology.

- Set the About description and topics above, without implying an official CoinMarketCap corporate repository or bank certification.
- Upload [social-preview.png](../assets/social-preview.png) under Settings → Social preview. This original static asset is 1280 × 640 and below 1 MB, following [GitHub's guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview). Committing it does not activate the preview automatically.
- Keep the README's actual synthetic output overview and artifact links. GitHub renders PNG/Markdown directly; the local HTML report is not a hosted app.
- After the first successful remote check, an Actions badge may link to the real checks.yml workflow. Do not insert a passing-status graphic before that run exists.
- The website field can remain empty until there is an actual public documentation or demo site. No Pages deployment is implied.

After the release exists, verify these intended targets:

- Repository: `https://github.com/macrobombastic/stablecoin-snapshot-audit`
- Release: `https://github.com/macrobombastic/stablecoin-snapshot-audit/releases/tag/v0.2.0`
- File version: package metadata and generated manifests must report 0.2.0.

GitHub displays repository HTML files as source rather than a running local application. Show screenshots in the README, link to readable Markdown, and explain how to open the report locally after cloning/downloading. Do not imply that a static HTML link is an already hosted application.

## Release check

Run the existing offline tests and one key-free fixture in a fresh checkout. Inspect the public source tree and release archive; verify author metadata and that only independently synthetic examples are included. Keep the actual key local. Confirm repo/release links, sample labels and README images before publishing.
