# Stablecoin Snapshot Audit

One CoinMarketCap API call → an HTML research brief, five editable PowerPoint slides, reusable charts, and auditable CSV/JSON in seconds.

[![Checks](https://github.com/macrobombastic/stablecoin-snapshot-audit/actions/workflows/checks.yml/badge.svg)](https://github.com/macrobombastic/stablecoin-snapshot-audit/actions/workflows/checks.yml) [![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-2459D3)](pyproject.toml) [![License: MIT](https://img.shields.io/badge/License-MIT-147D76)](LICENSE)

[Quickstart](#quickstart--fixture-and-live) · [Sample output](#sample-output) · [Methodology](docs/METHODOLOGY.md) · [Documentation](docs/README.md)

## Problem

A stablecoin research note needs checked observations, figures, interpretation and meeting slides. This tool generates those deliverables from one evidence pack, so each starts with the same values and source records.

Select up to ten reviewed USD-referenced assets: **USDT, USDC, Dai, USDe, RLUSD, PYUSD, USDG, FDUSD, USDD and USD1**. U.S. Treasury bill context keeps its own observation date. Open the report, reuse the CSV, or edit the slides in a compatible presentation editor.

## 30-second terminal demo

![Actual synthetic outputs: a local research brief, a source-labeled figure and an editable presentation preview.](docs/assets/output-overview.png)

**Synthetic offline example.** [Read the sample brief](examples/research-light/report.md) · [Download the five-slide PPTX](examples/research-light/presentation.pptx) · [Inspect the CSV](examples/research-light/snapshot.csv)

The existing [terminal recording](docs/demo/terminal-demo.cast) runs the fixture without network requests. Download it for an asciinema-compatible player, or open `docs/demo/terminal-demo.html` locally.

## Quickstart — fixture and live

**Requires Python 3.11+ and [uv](https://docs.astral.sh/uv/).** The offline fixture runs in under 30 seconds after setup; live setup is designed for under five minutes with a suitable CoinMarketCap API key. [Measured validation](docs/icm/VALIDATION.md) records the tested environment.

```bash
git clone https://github.com/macrobombastic/stablecoin-snapshot-audit.git
cd stablecoin-snapshot-audit
uv sync --frozen --python 3.11
uv run --frozen python run.py --sample --open
```

This opens `report.html` from a new folder under `out/`. No API key or account is needed for the sample (`--sample` is an alias for `--mode fixture`). Open the report's export links to reuse the slides, article draft and data.

A terminal shows a readable summary of the files, elapsed time and reported credits. For scripts, use `--json`; piped output stays JSON by default. Force readable output with `--human`.

Choose a subset instead of the default ten assets:

```bash
uv run --frozen python run.py --list-assets
uv run --frozen python run.py --mode fixture --symbols USDT,USDC,RLUSD,PYUSD,USDG,USDe --open
```

For live mode, copy the empty template and edit `.env` locally:

```bash
cp .env.example .env
# Set COINMARKETCAP_API_KEY in .env, then:
uv run --frozen python run.py --mode live --open
```

Live mode uses one CoinMarketCap API v3 quote batch in USD for the selected IDs, plus a separate free U.S. Treasury request. One through ten assets fit within **one credit per quote request** under the documented allowance; actual receipts can report zero, and a bounded retry can consume another. Basic or higher access is documented; actual key access can differ. See the [official endpoint reference](https://coinmarketcap.com/api/documentation/pro-api-reference/cryptocurrency/).

[Usage guide](docs/USAGE.md): themes, missing/stale fixture, commentary, exit codes, macOS launchers, Windows CLI and installation without uv. Never put a real key in commands, screenshots, issues or commits.

## Sample output

| Deliverable | Included files | Use |
| --- | --- | --- |
| Research brief | `report.html`, `report.md` | Read observations, source dates and quality notes. |
| Meeting slides | `presentation.pptx` | Edit five slides with native text, table and chart data. |
| Article draft | `article.md` | Add your reviewed interpretation to the factual draft. |
| Figures | `snapshot.png`, `snapshot.svg` | Reuse a chart with its source, units and dates. |
| Data | `snapshot.csv`, `snapshot.json`, `macro.json` | Continue in Excel, a script or an agent workflow. |
| Evidence | `quality.json`, `findings.json`, `manifest.json` | Trace flags, factual claims, source receipts and fingerprints. |

[Research Light](examples/research-light/report.md) · [Print Mono](examples/print-mono/report.md) · [Missing/stale example](examples/missing-stale/report.md)

All checked-in market observations are invented fixtures, clearly labeled as synthetic. GitHub displays HTML as source: clone/download and open `examples/research-light/report.html` locally, keeping companion files together. No PowerPoint installation is needed to generate PPTX; a compatible editor is needed to edit it. External edits do not update the other formats automatically.

## Methodology and limitations

Every output carries source attribution, UTC timestamps or the source's date-only observation, units, windows and data flags. Missing values stay missing; a measured zero stays zero. Financial quantities use decimal strings or null in JSON, and blank cells for missing CSV values.

The [reviewed asset catalog](docs/ASSETS.md) pins identities to CoinMarketCap IDs. It is a curated selection, not an automatic market-cap ranking. Quote, asset-record, receipt and generation times stay separate. Default freshness is 300 seconds for quotes and seven calendar days for macro context; independent supply observation time is unknown.

Signed deviation from a USD 1 reference is descriptive. Volume is not market depth, supply is not verified reserves, and Treasury's 13-week coupon-equivalent yield is separate context. A snapshot does not establish historical trends or causality. An analyst must review the article and interpretation before reuse.

Read the [full methodology](docs/METHODOLOGY.md) and [validation record](docs/icm/VALIDATION.md), including limits on client adoption evidence, PowerPoint UI verification and live-data redistribution. Original code, themes and synthetic fixtures use [MIT](LICENSE); real provider data retains its own terms.

## Repository structure

```text
src/stablecoin_snapshot/   Acquisition, checks and export renderers
examples/                 Synthetic packs and report screenshots
scripts/                  macOS launchers
tests/                    Offline behavioral and output checks
tools/                    Sample generation and artifact verification
docs/                     Usage, methodology, visuals and research
  icm/                    Specification, architecture, tasks and decisions
.github/                  CI, ownership and issue templates
```

Run checks with `uv run --frozen python -m unittest discover -s tests -v`. Generated runs, credentials, environments and release archives stay outside Git. See [Contributing](CONTRIBUTING.md) for a reproducible issue or change.

[Specification](docs/icm/SPEC.md) · [Architecture](docs/icm/ARCHITECTURE.md) · [Tasks](docs/icm/TASKS.md) · [Decisions](docs/icm/DECISIONS.md) · [Agent entry](AGENTS.md)

Built and maintained by **[Diogo Campos (@macrobombastic)](https://github.com/macrobombastic)**.

## Official CoinMarketCap API

[CoinMarketCap API documentation](https://coinmarketcap.com/api/documentation/) · [Official cryptocurrency endpoint reference](https://coinmarketcap.com/api/documentation/pro-api-reference/cryptocurrency/)
