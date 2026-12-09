# Where the offline fixtures came from

Per docs/decisions/0002-where-each-number-comes-from.md. Each fixture file is an
exact copy of that repo's file at the commit named here, on its `main` branch. To
refresh a fixture, copy the file again from a newer commit and update the commit
here; nothing else in the tests needs to change unless the file's shape changed too.

- `bank-filings-rag` at `df3968770af4aa58b01a66428721bc714e1c09c8`: `CLAIMS.md` `reports/metrics.json`
- `household-credit-stress` at `0dbfbe068ce52e0dbe7c2c78a2090f4893da3528`: `CLAIMS.md` `reports/metrics.json`
- `bank-var-backtest` at `fc26069e87f12def2b1bb179f23d24c69d7dd8d1`: `CLAIMS.md` `reports/metrics.json`
- `nyc-rideshare-congestion` at `d6da0151ac460ec00804722d441d2d0e098a821d`: `CLAIMS.md` `reports/extended.json`
- `second-look` at `a70bb9fbde3aaa4f8e4936eb4f1ebe739067e4cc`: `CLAIMS.md` `reports/metrics.json`
- `credit-risk-scorecard` at `1bbbe19916034ec861d8937163a9bf368a69d874`: `CLAIMS.md` `reports/metrics.json` `reports/weighting_check.json`

All six are used by `projects.toml`.
