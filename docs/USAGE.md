# Usage

Start with the [README quickstart](../README.md#quickstart--fixture-and-live). Generation requires Python 3.11+; reading existing reports does not. Run from the repository root.

## Select assets

```bash
uv run --frozen python run.py --list-assets
uv run --frozen python run.py --mode fixture --symbols USDT,USDC,RLUSD,PYUSD,USDG,USDe --open
uv run --frozen python run.py --mode live --symbols RLUSD PYUSD USDG USDe --open
```

Selections accept comma- or space-separated symbols, case-insensitively, and preserve your order. Choose one through ten entries from the [reviewed catalog](ASSETS.md). Unknown, empty or duplicate selections fail before credentials are read or requests made. The fixed ID mapping avoids per-run discovery requests and ticker ambiguity.

## Themes and data issues

```bash
uv run --frozen python run.py --mode fixture --theme print-mono --output out/mono
uv run --frozen python run.py --mode fixture --scenario missing-stale --output out/partial
```

Themes are `research-light` and `print-mono`. The partial scenario writes its output and deliberately exits **2**. It contains an old USDT quote, absent USDC and missing Dai price, while zero Dai volume remains zero. Existing output directories are never overwritten; choose another path when repeating a named run.

CLI stdout is a readable summary in a terminal and a JSON receipt when piped. `--human` and `--json` select a format explicitly. `--sample` runs the offline synthetic example and cannot be combined with `--mode live`. The sample reports zero actual API credits; live receipts retain the provider-reported credit count, including zero or unknown. File checkmarks describe an already published pack, not simulated progress. Exit **0** means complete under the declared data rules, **2** means partial output with visible issues, and **1** means fatal failure with no published complete pack. These are data checks, not investment-risk grades. Inspect `quality.json` and source receipts in `manifest.json`.

Use `uv run --frozen python run.py --help` for freshness limits, the environment-file path and other options. Quote freshness defaults to 300 seconds, future-time tolerance to 60 seconds and macro freshness to seven calendar days.

## Add analyst commentary

```bash
uv run --frozen python run.py --mode fixture --commentary-file examples/analyst-commentary.txt --output out/commented
```

Author commentary is labeled unverified and is never treated as a calculated finding. The slide may show a labeled excerpt; the full text stays in the article, HTML and findings JSON. External edits to a generated document do not update the other formats. PNG is static; SVG typography is outlined for portable display.

## Credentials and live requests

Copy `.env.example` to `.env` and set `COINMARKETCAP_API_KEY` locally. Environment values take precedence over the local file. Never paste the value into a command, report, screenshot, issue or commit. Keep live runs under ignored `out/`.

The selected IDs use one v3 latest-quote USD batch. The [documented allowance](https://coinmarketcap.com/api/documentation/pro-api-reference/cryptocurrency/) is one credit per 250 assets returned, rounded up. One to ten assets therefore use one credit per successful quote request. A transient failure permits at most one bounded retry, potentially consuming another credit. There is no silent fixture fallback in live mode. Treasury is a separate free request with no account or key.

## macOS and Windows

On macOS, double-click [run-demo.command](../scripts/run-demo.command) or [run-live.command](../scripts/run-live.command) after setup. The launcher generates a pack and opens it. The launchers are under scripts/ to keep the root focused.

On Windows, use the CLI. With a standard virtual environment, its Python executable is `.venv\Scripts\python.exe`. No Windows double-click launcher is shipped; Windows execution has not been independently tested. A PowerPoint installation is not needed to generate PPTX files. Use a compatible presentation editor to inspect/edit them.

## Installation without uv

Install the same pinned runtime dependencies:

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install --require-hashes -r requirements.lock
.venv/bin/python run.py --mode fixture --open
```

Replace `.venv/bin/python` with the Windows virtual environment executable on Windows. The source launcher reads the local src/ package.
