# Iliya Valizadeh

**I publish forecasts before the real numbers come out, then score them where anyone can check.**

So far that is {{ household_credit_stress.live_written }} forecasts of Canadian mortgage arrears, with {{ household_credit_stress.live_scored }} scored because their month has arrived.
It is too early to say my model beats a simple rule, and the record says so. My first
forecast of home improvement store sales has been scored too. Six month forecasts for
hundreds of other store types and provinces are now public, waiting for the real figures.
The dates are in git, so I cannot change a guess afterwards without it showing.

- [Mortgage arrears record](https://github.com/Iliya-Valizadeh/household-credit-stress/blob/main/ledger/forecasts.csv)
- [Store sales record, every store type and province](https://github.com/Iliya-Valizadeh/retail-demand-forecast/blob/main/published_all_series.csv)

I study Data Science (BSc, co-op) at York University in Toronto, graduating April 2028.
I am seeking a Winter 2027 internship, or a Summer 2027 internship or co-op, in data
science, data engineering, or risk. Every repo below traces each reported number to
code in CLAIMS.md and lists its limits plainly. Stack: Python, SQL, TensorFlow,
LightGBM, BigQuery, Airflow, DuckDB, PySpark and Delta Lake, FAISS, pytest.

## Projects

A script fills in the numbers below from each repo's results, and only if that repo's
`CLAIMS.md` lists them. Each repo also records its design choices and has a page on
what is weak.

{{ project_table }}

## Newer work

- [retail-demand-forecast](https://github.com/Iliya-Valizadeh/retail-demand-forecast): store sales forecasts for Canada, by store type and province, with BigQuery ML, Dataform SQL and a tested Airflow job. One shared model beat a plain "same month last year" rule on most series. It lost on home improvement stores, so that forecast still uses the plain rule.
- [retail-search-ranking](https://github.com/Iliya-Valizadeh/retail-search-ranking): ranks products for real shopping queries with keyword match, sentence embeddings and a LightGBM ranker, then sorts the queries it gets wrong by cause. Negation such as "laptop not chromebook" is the biggest group.
- [ab-testing-toolkit](https://github.com/Iliya-Valizadeh/ab-testing-toolkit): small tested tools for reading A/B tests, then a real retail email experiment read end to end, with a holdout check for customers the email was not aimed at.
- Version 2 of [credit-risk-scorecard](https://github.com/Iliya-Valizadeh/credit-risk-scorecard): all seven Home Credit tables, a LightGBM and CatBoost blend chosen on cross-validation, and the choice committed to git before the test set was scored once.
- [sba-loan-losses](https://github.com/Iliya-Valizadeh/sba-loan-losses): which small business loans lose the most money. The same summaries are built in DuckDB, in a Delta Lake table and in PySpark, and the three versions are checked against each other.
- A PyTorch network as a challenger in [credit-risk-scorecard](https://github.com/Iliya-Valizadeh/credit-risk-scorecard). LightGBM still ranks better.
- An agent loop in [bank-filings-rag](https://github.com/Iliya-Valizadeh/bank-filings-rag) that runs on a local model and refuses any answer whose page citations do not check out.

## How I work

- I now write down how a project will be judged before I see any results. The second-look [evaluation plan](https://github.com/Iliya-Valizadeh/second-look/blob/main/docs/eval_plan.md) was committed before any evaluation code.
  My two older projects got their plans later, and each plan says so in its title ([example](https://github.com/Iliya-Valizadeh/credit-risk-scorecard/blob/main/docs/eval_plan.md)).
- Every number has a source. Each data project has a `CLAIMS.md` that links each number to the file and command that made it ([example](https://github.com/Iliya-Valizadeh/credit-risk-scorecard/blob/main/CLAIMS.md)).
  CI fails when a number in the docs has no row there ([the check](https://github.com/Iliya-Valizadeh/ds-project-standard/blob/main/tools/claims_check.py)).
- I say what is weak before a reader finds it.
  Each data project ranks its limits by how much they could change the result ([example](https://github.com/Iliya-Valizadeh/second-look/blob/main/docs/whats_weak.md)).

## Also

Sponsor prize, Federato challenge at Hack the North 2026 ·
DataCamp Associate Data Scientist (assessed), 2026 ·
Co-president, York University Data Science Community

iliyavalizadeh60@gmail.com · [LinkedIn](https://www.linkedin.com/in/iliya-valizadeh) · [iliya-valizadeh.github.io](https://iliya-valizadeh.github.io)
