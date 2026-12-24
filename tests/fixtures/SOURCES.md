# Where the offline fixtures came from

Per docs/decisions/0002-where-each-number-comes-from.md. Each fixture file is an
exact copy of that repo's file at the commit named here, on its `main` branch. To
refresh a fixture, copy the file again from a newer commit and update the commit
here; nothing else in the tests needs to change unless the file's shape changed too.

- `bank-filings-rag` at `0ed6c60b1ae90eec73b660c3116e2da48e80e913`: `CLAIMS.md` `reports/metrics.json` `reports/retrieval_test_v2.json` `reports/question_counts.json` `reports/router_test.json`
- `bank-var-backtest` at `23adb83c694354445bbb579821ae4776ed6ae15a`: `CLAIMS.md` `reports/multi_asset.json` `reports/agent_test.json` `reports/options_book.json` `reports/study/summary.json`
- `credit-risk-scorecard` at `b7b7493bdfaea08c9b93da70cbd1a3aa37f5c0b2`: `CLAIMS.md` `reports/metrics.json` `reports/v2_final.json` `reports/full_final.json` `reports/rate_leak.json`
- `household-credit-stress` at `06635bc8c5bec1d7ddd4996369fd11fef620f69a`: `CLAIMS.md` `reports/metrics.json` `reports/ledger_score.json`
- `loan-vintage-monitor` at `aac310ad0f26dd2233fcc68b1e3f7374150faaac`: `CLAIMS.md` `reports/metrics.json`
- `nyc-rideshare-congestion` at `0d1c972e3aaaac686952f9106c6e07a99b14e937`: `CLAIMS.md` `reports/extended.json`
- `pillar3-pd-backtest` at `46884be0dbb3d61700f89510f717cfbf1dde3719`: `CLAIMS.md` `reports/backtest_summary.json` `reports/wholesale_summary.json`
- `retail-demand-forecast` at `0df952bac97b9dabebbd88b5c7e396bcc0d34abc`: `CLAIMS.md` `live_check.json` `live_scores.json` `results_global.json`
- `second-look` at `09792d4eb2516ff41600fc732f569edcba776729`: `CLAIMS.md` `reports/metrics.json`
- `promo-uplift` at `ef5b802ed77686da6343c2d7ae010ebd27814ab0`: `reports/headline.json` `CLAIMS.md`
- `customer-value` at `a4ba6bbb42e71d1440e6073afd0c3680b32c32aa`: `reports/headline.json` `CLAIMS.md`
- `retail-search-ranking` at `0ebe335afed491e03fca97f831b4a4579ab9eaf8`: `reports/headline.json` `CLAIMS.md`

All twelve are used by `projects.toml`.
