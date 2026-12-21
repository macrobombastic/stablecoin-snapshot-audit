# v0.2.0 — stablecoin research, ready to reuse

One CoinMarketCap API quotes batch produces a dated research pack: an HTML brief, five editable PowerPoint slides, an article draft, PNG/SVG figures and auditable CSV/JSON.

- Ten reviewed USD-referenced assets by default, with ordered `--symbols` selection and offline `--list-assets`.
- Explicit numeric identities, UTC source/receipt/generation times, units, missing/stale flags and claim lineage.
- An offline synthetic mode with no key and a keyed live mode using the same processing/export path.
- Research Light and Print Mono themes; native editable slide text, table and chart data.
- Separately dated official U.S. Treasury context.
- Mac launchers under scripts/, locked dependencies and offline CI.

## Try the sample

From the project directory:

```bash
uv sync --frozen --python 3.11
uv run --frozen python run.py --mode fixture --open
```

To select a smaller set:

```bash
uv run --frozen python run.py --mode fixture --symbols RLUSD,PYUSD,USDG,USDe --open
```

Generated files stay under out/. Set the CoinMarketCap API key locally to use live mode. The observed ten-asset live quote request reported one credit; retries can consume more. Treasury is a separate key-free request.

## Scope

This is a descriptive current snapshot, not historical analysis, reserve verification or an investment-risk score. Included examples are synthetic. Real provider data retains its applicable terms. [Validation](../icm/VALIDATION.md) records tested behavior and remaining limits.

Author and maintainer: **Diogo Campos (@macrobombastic)**. Original code, layouts and synthetic examples are MIT licensed.
