# Contributing

Maintainer: [Diogo Campos (@macrobombastic)](https://github.com/macrobombastic).

## Report a reproducible issue

Try the offline fixture first and include the command, package/Python version, operating system, expected result and observed result. Use synthetic data or sanitized error messages. Never attach credentials, .env files, private client information or unlicensed live data.

For a workflow request, describe the report, spreadsheet or meeting task, the current workaround, and the artifact you need to reuse. Requests for a broader platform should first establish a concrete missing task.

## Make a small change

Use the locked setup in the README and run:

```bash
uv run --frozen python -m unittest discover -s tests -v
uv run --frozen python run.py --mode fixture --output out/change-review
```

Keep changes focused. Explain the behavior and relevant checks in the pull request. Data-handling changes must preserve identity, decimal values, source/time attribution and explicit missing/stale flags. Update [ICM decisions](docs/icm/DECISIONS.md) when the documented contract changes. Use English for code and public documentation and spell CoinMarketCap in full.

Do not commit generated live runs, credentials, build archives or virtual environments. Source citations and dependency license notices must remain intact.
