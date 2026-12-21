# Reviewed asset catalog

Catalog version 1.0.0, reviewed on 2026-12-20 UTC. Default: all ten assets. Use `--symbols` to select one through ten in your preferred order, or `--list-assets` to inspect identities offline.

| CLI symbol | CoinMarketCap ID | Name | Official asset page |
| --- | ---: | --- | --- |
| USDT | 825 | Tether USDt | [Tether USDt](https://coinmarketcap.com/currencies/tether/) |
| USDC | 3408 | USDC | [USDC](https://coinmarketcap.com/currencies/usd-coin/) |
| DAI | 4943 | Dai | [Dai](https://coinmarketcap.com/currencies/multi-collateral-dai/) |
| USDe | 29470 | Ethena USDe | [Ethena USDe](https://coinmarketcap.com/currencies/ethena-usde/) |
| RLUSD | 34387 | Ripple USD | [Ripple USD](https://coinmarketcap.com/currencies/ripple-usd/) |
| PYUSD | 27772 | PayPal USD | [PayPal USD](https://coinmarketcap.com/currencies/paypal-usd/) |
| USDG | 33793 | Global Dollar | [Global Dollar](https://coinmarketcap.com/currencies/global-dollar-usdg/) |
| FDUSD | 26081 | First Digital USD | [First Digital USD](https://coinmarketcap.com/currencies/first-digital-usd/) |
| USDD | 19891 | USDD | [USDD](https://coinmarketcap.com/currencies/usdd/) |
| USD1 | 36148 | World Liberty Financial USD | [World Liberty Financial USD](https://coinmarketcap.com/currencies/usd1/) |

The identities were checked against the public CoinMarketCap API `/v1/cryptocurrency/map`, matching numeric ID, name, symbol and slug. Its response included ticker collisions, including USDG, USD1, DAI, USDT and USDe; some inactive rows were present despite the active-status filter. The reviewed IDs above are deliberate selections, not a highest-rank guessing rule. Runtime requests use IDs and validate the returned ID/symbol pairs exactly. Case-insensitive CLI input retains the canonical `USDe` spelling in outputs.

`--symbols USDT,USDC,RLUSD` and `--symbols usdt usdc rlusd` select the same identities. Empty, duplicate or unreviewed symbols are rejected before key access or network calls. To add another asset, review its ID/slug, USD reference and relevant methodology first, then update the packaged `assets.json` and fixtures/tests.

The catalog is a curated USD-referenced research selection, not the current top ten by market capitalization. Instruments may use different stabilization mechanisms and have different backing, legal rights and risks. Do not infer reserve equivalence or suitability from inclusion.

The documented v3 latest-quote rule is one credit per 250 returned assets, rounded up, plus additional conversion currencies beyond the first. All supported selections use one USD conversion, so one through ten assets have the same expected one-credit quote request. The runtime never performs a per-run map lookup. Retries may consume additional credits; actual reported credit metadata is retained. [Official reference](https://coinmarketcap.com/api/documentation/pro-api-reference/cryptocurrency/), [credit-batch changelog](https://coinmarketcap.com/api/documentation/changelog).
