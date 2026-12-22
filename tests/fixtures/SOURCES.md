# Where the offline fixtures came from

Per docs/decisions/0002-where-each-number-comes-from.md. Each fixture file is an
exact copy of that repo's file at the commit named here, on its `main` branch. To
refresh a fixture, copy the file again from a newer commit and update the commit
here; nothing else in the tests needs to change unless the file's shape changed too.

- `bank-filings-rag` at `0ed6c60b1ae90eec73b660c3116e2da48e80e913`: `CLAIMS.md` `reports/metrics.json` `reports/retrieval_test_v2.json` `reports/question_counts.json` `reports/router_test.json`
- `bank-var-backtest` at `cca4b0865fadb96c94d35afeccde7f7550ac09b3`: `CLAIMS.md` `reports/metrics.json`
- `credit-risk-scorecard` at `eaf3c60616838b2989b624cd7f5453a9a786694e`: `CLAIMS.md` `reports/metrics.json` `reports/v2_final.json` `reports/full_final.json`
- `household-credit-stress` at `06635bc8c5bec1d7ddd4996369fd11fef620f69a`: `CLAIMS.md` `reports/metrics.json` `reports/ledger_score.json`
- `loan-vintage-monitor` at `c361773f8112b3b1547e12c74adeb8c2bc8bb3e0`: `CLAIMS.md` `reports/metrics.json`
- `nyc-rideshare-congestion` at `9a88bb4e8fb89779eea5d0efb8ef1703be7d5bee`: `CLAIMS.md` `reports/extended.json`
- `pillar3-pd-backtest` at `7df678482c594aae6a6b609bcf0a23f61df339bd`: `CLAIMS.md` `reports/backtest_summary.json`
- `retail-demand-forecast` at `0ed979d2b5b2e94f9f5b0dfe835806345d67a219`: `CLAIMS.md` `live_check.json` `live_scores.json`
- `second-look` at `09792d4eb2516ff41600fc732f569edcba776729`: `CLAIMS.md` `reports/metrics.json`

All nine are used by `projects.toml`.
