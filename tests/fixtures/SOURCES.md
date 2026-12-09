# Where the offline fixtures came from

Per docs/decisions/0002-where-each-number-comes-from.md. Each fixture file is an
exact copy of that repo's file at the commit named here, on its `main` branch. To
refresh a fixture, copy the file again from a newer commit and update the commit
here; nothing else in the tests needs to change unless the file's shape changed too.

- `bank-filings-rag` at `df3968770af4aa58b01a66428721bc714e1c09c8`: `CLAIMS.md` `reports/metrics.json`
- `bank-var-backtest` at `cca4b0865fadb96c94d35afeccde7f7550ac09b3`: `CLAIMS.md` `reports/metrics.json`
- `credit-risk-scorecard` at `1bbbe19916034ec861d8937163a9bf368a69d874`: `CLAIMS.md` `reports/metrics.json` `reports/weighting_check.json`
- `household-credit-stress` at `faa475e0143f38032c2479f9fedf56b7b3ea2b20`: `CLAIMS.md` `reports/metrics.json`
- `loan-vintage-monitor` at `c361773f8112b3b1547e12c74adeb8c2bc8bb3e0`: `CLAIMS.md` `reports/metrics.json`
- `nyc-rideshare-congestion` at `9a88bb4e8fb89779eea5d0efb8ef1703be7d5bee`: `CLAIMS.md` `reports/extended.json`
- `pillar3-pd-backtest` at `7df678482c594aae6a6b609bcf0a23f61df339bd`: `CLAIMS.md` `reports/backtest_summary.json`
- `second-look` at `09792d4eb2516ff41600fc732f569edcba776729`: `CLAIMS.md` `reports/metrics.json`

All eight are used by `projects.toml`.
