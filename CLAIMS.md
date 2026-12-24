# Claims

This repo makes no numbers of its own. Every number in `README.md` comes from another
repo, through `scripts/render_readme.py`:

- `projects.toml` names, for each shown number, the source repo, the key in that repo's
  `reports/metrics.json`, and the row in that repo's own `CLAIMS.md` that covers it.
- The script shows a number only when that row exists, covers the key, and already
  holds the same value. Otherwise it writes nothing.
- `data/sources.json` records the commit of each source repo that fed the numbers, so
  each one can be traced by hand.

The rules are in [ADR 0002](docs/decisions/0002-where-each-number-comes-from.md).

The table below is for numbers in this repo's own docs. Small whole numbers (0 to 10),
years, dates and version numbers are skipped. To skip one line by hand, add the comment
`<!-- not-a-claim -->` to it.

| Claim | Value | Source | Command |
|---|---|---|---|
| Models page, M1: days, limit passed, expected | 4,613, 61, 46 | `data/models.json#m1` | `make multi` in that repo |
| Models page, M2: days, limit passed, expected | 4,604, 44, 46 | `data/models.json#m2` | `make desk` in that repo |
| Models page, M3: applicants in the test part | 61,503 | `data/models.json#m3` | see that repo |
| Models page, M4: expected and real loss over ten years, billions | 10.1, 7.0 | `data/models.json#m4` | `python src/expected_loss.py --test` in that repo |
| Models page, M7: series, average miss, simple rule | 350, 5.67%, 7.01% | `data/models.json#m7` | `python global_model.py` in that repo |
| Models page, M8: cases, errors found, errors planted | 48, 27, 35 | `data/models.json#m8` | `make agent` in that repo |
| Models page, M9: markets, days, loss against GARCH | 64, 4,321, 5.1% | `data/models.json#m9` | `python study/summary.py reports/study` in that repo |
