# Iliya Valizadeh

**I publish forecasts before the real numbers come out, then score them where anyone can check.**

My October 2026 forecast for Canadian home improvement stores came within {{ retail_demand_forecast.live_miss }}% of the
real number. I posted it the day before Statistics Canada released the figure. It came from a
simple seasonal rule, because my bigger model does worse on that one series. Another
{{ retail_demand_forecast.posted }} forecasts for {{ retail_demand_forecast.series }} retail series are public now, along with {{ household_credit_stress.live_written }} for mortgage
arrears. Each one gets checked when its month arrives. On December 22, 2026 I also started
publishing a daily 99% Value at Risk (VaR), a loss limit, for a book of stocks, bonds,
currencies and commodities before the market opens.

I work this way because a business has to plan before it knows the answer. The dates are
in git, so I cannot change a guess afterwards without it showing.

It is still early. One month of store sales and {{ household_credit_stress.live_scored }} arrears forecasts are scored so far,
and the daily market record has only just begun.

- [Store sales record, every store type and province](https://github.com/Iliya-Valizadeh/retail-demand-forecast/blob/main/published_all_series.csv)
- [Mortgage arrears record](https://github.com/Iliya-Valizadeh/household-credit-stress/blob/main/ledger/forecasts.csv)
- [Daily market risk record](https://github.com/Iliya-Valizadeh/bank-var-backtest/tree/main/reports/live)

## Start with these six

### [Market risk models](https://github.com/Iliya-Valizadeh/bank-var-backtest)

Prices a sold S&P 500 option, a swap and a currency forward, then tests four VaR models on {{ bank_var_backtest.option_days }} days. Losses passed the delta model's limit {{ bank_var_backtest.option_delta }} times, against {{ bank_var_backtest.option_expected }} expected. Full revaluation, which prices every position again, brought that to {{ bank_var_backtest.option_full }}, which passes the Kupiec test but not Christoffersen's, because the losses still come in groups. It also works out the capital that OSFI, Canada's bank regulator, would ask for and the loss in the Fed's 2026 market shock. R gets the same capital.

I also taught one model on 64 markets and tested it against GARCH, the usual model. The test plan was public first and the test ran once, on 2010 to 2026. The loss was {{ bank_var_backtest.study_loss }}% lower.

### [Store sales forecasts](https://github.com/Iliya-Valizadeh/retail-demand-forecast)

What a store chain needs to plan the next six months. In past data, one shared model missed by {{ retail_demand_forecast.model_miss }}% on average over {{ retail_demand_forecast.series }} series, against {{ retail_demand_forecast.simple_miss }}% for repeating last year's month. Built with BigQuery, Dataform and a tested Airflow job.

### [Product search](https://github.com/Iliya-Valizadeh/retail-search-ranking)

[Try it in your browser](https://iliya-valizadeh.github.io/retail-search-ranking/?q=drill%20without%20battery). Type "drill without battery" and my model shows drills, while keyword match shows a chainsaw. I trained a small transformer on real shopping searches. It scored {{ search.better }} better than keyword match on {{ search.queries }} searches it had never seen.

### [Credit risk scorecard](https://github.com/Iliya-Valizadeh/credit-risk-scorecard)

Ranks loan applicants by risk and turns the score into a real probability. I saved my final choice in git before I looked at the test results.

### [Default forecasts of Canadian banks](https://github.com/Iliya-Valizadeh/pillar3-pd-backtest)

Checks the probability of default (PD) that five Canadian banks gave each group of borrowers against the defaults that followed. It covers {{ pillar3_pd_backtest.bands }} retail and {{ pillar3_pd_backtest.business_bands }} business PD bands, all from public Pillar 3 reports.

### [Bank report question answering](https://github.com/Iliya-Valizadeh/bank-filings-rag)

Ask about an annual report from RBC, TD or BMO and see the page behind the answer. I ran {{ bank_filings_rag.n_lookalike }} lookalike questions to fool it and none got a wrong checked answer.

I also keep [a list of my models](docs/models.md) with the fields a Canadian bank has to track, and it says
which ones not to trust.

## About me

I'm in my third year of Data Science at York University in Toronto (BSc, co-op), and I graduate in April 2028.
Last summer I worked as a data science researcher there. I turned a weekly Excel job into a short Python script and built a Tableau dashboard the team still uses.

I'm looking for a Winter 2027 internship, or a Summer 2027 internship or co-op, in data
science, data engineering or risk. I work in Python, SQL, R, TensorFlow, LightGBM, XGBoost, BigQuery, Airflow,
Databricks, DuckDB and Tableau.

## All projects

Open this for every project with its main finding and number. A script fills the numbers in from each repo,
and only if that repo's `CLAIMS.md` lists them.

<details>
<summary>Show all projects</summary>

{{ project_table }}

### Newer work

- [ab-testing-toolkit](https://github.com/Iliya-Valizadeh/ab-testing-toolkit): small tested tools for reading A/B tests, then a real retail email experiment read end to end, with a holdout check for customers the email was not aimed at.
- The third version of [credit-risk-scorecard](https://github.com/Iliya-Valizadeh/credit-risk-scorecard): it reads each person's full loan history. I committed my choice of model to git before I scored the test part. It also has a quick check that tells me in seconds if a new group of features is worth keeping.
- [sba-loan-losses](https://github.com/Iliya-Valizadeh/sba-loan-losses): how much a bank should set aside for US small business loans under IFRS 9 and CECL, tested on ten years the model never saw. It ranks the loans well and sets aside too much, and the page shows both. It also runs the Fed's 2026 recession on them, with the three versions that failed first. A Tableau dashboard shows which loans lose the most.
- A PyTorch network as a challenger in [credit-risk-scorecard](https://github.com/Iliya-Valizadeh/credit-risk-scorecard). LightGBM still ranks better.
- An agent loop in [bank-filings-rag](https://github.com/Iliya-Valizadeh/bank-filings-rag) that runs on a local model and refuses any answer whose page citations do not check out.

</details>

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
