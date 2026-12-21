# Dependencies and data terms

The original code, generic layouts/themes, documentation and independently authored synthetic fixture values use the repository's MIT license. No third-party report, bank template, source response, logo or proprietary methodology is copied into the runtime or public examples.

## Runtime and build

Direct runtime dependencies are Matplotlib 3.11.2 and python-pptx 1.0.2. The former provides local figure rendering under its upstream license; the latter is MIT-licensed and provides native PPTX objects. Installed distributions retain their own license files and notices. No source fork is vendored.

`uv.lock` records the resolved runtime graph and registry hashes. `requirements.lock` exports pinned, hashed runtime dependencies for pip, with Python-version markers. The build backend is pinned separately to hatchling 1.33.0. Python 3.11 is the locally exercised runtime; other supported versions/operating systems need their own verification. Dependency installation may need network access; fixture execution does not.

Upstream references:

- [Matplotlib license](https://matplotlib.org/stable/project/license.html).
- [python-pptx repository and MIT license](https://github.com/scanny/python-pptx).
- [python-pptx package metadata](https://pypi.org/project/python-pptx/).
- [hatchling package metadata](https://pypi.org/project/hatchling/).

## Market and government data

CoinMarketCap API access and data use follow the account's applicable [personal API terms](https://coinmarketcap.com/legal/pro-api-terms-personal/) or [commercial API terms](https://coinmarketcap.com/legal/pro-api-terms-commercial/). An observed successful request establishes access to that operation at that time; it does not identify the account plan, grant commercial rights or unlimited credits, or establish redistribution rights. Never publish a user's key or infer reserve/solvency findings from reported market fields. A free-access endpoint is not a blanket license for bank reporting or external distribution.

Treasury context comes from the documented [daily interest-rate XML feed](https://home.treasury.gov/treasury-daily-interest-rate-xml-feed). Preserve source attribution, the exact 13-week coupon-equivalent definition and calendar observation date. Public access is not a reason to relabel date-only data as an exact UTC publication time.

Real source data does not inherit the code license. Local live output stays ignored under `out/`; public examples are synthetic. Review applicable terms before any real-data release or article publication. This local build does not claim that review has been completed for every distribution context.

## Local verification tools

Chrome/Playwright, LibreOffice and PDF rendering were used separately for local artifact inspection. They are not runtime requirements or paid service dependencies. No browser profile, cloud account or private client document is bundled. Reader-specific verification is recorded in [validation](icm/VALIDATION.md); it does not establish compatibility with every bank's software or deployment policy.
