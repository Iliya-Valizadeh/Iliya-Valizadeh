# Iliya Valizadeh

**I publish forecasts before the real numbers come out, then score them where anyone can check.**

My October 2026 forecast for Canadian home improvement stores came within 0.3% of the
real number. I posted it the day before Statistics Canada released the figure. Another
2,100 forecasts for 350 retail series are public now, along with 48 for mortgage
arrears. Each one gets checked when its month arrives.

I work this way because a business has to plan before it knows the answer. The dates are
in git, so I cannot change a guess afterwards without it showing.

It is still early. One month of store sales and 16 arrears forecasts are scored so far,
and my arrears model does not beat a simple rule yet.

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

| Project | What it is | Most interesting finding | Headline number |
|---|---|---|---|
| [retail-demand-forecast](https://github.com/Iliya-Valizadeh/retail-demand-forecast) | Forecasts monthly store sales in Canada for every store type and province with full Statistics Canada data. Each forecast is posted before the real number comes out and scored after. Built with BigQuery ML, Dataform SQL and a tested Airflow job. | One shared model beat the plain "same month last year" rule on most series in past data. It lost on home improvement stores, so that forecast still uses the plain rule. | My October 2026 home improvement forecast came within 0.3% of the real number. 2,100 more forecasts for 350 series are posted and waiting for their month |
| [credit-risk-scorecard](https://github.com/Iliya-Valizadeh/credit-risk-scorecard) | A model that ranks loan applicants by the risk that they miss payments, then turns that score into a probability. It uses the public Home Credit data from Kaggle. | I weighted the rare class, and the raw probabilities came out far too high. A check without the weighting shows it barely moved the ranking, and that model was already calibrated, so the weighting was not needed. Taking gender out of the model narrowed the gap in declines between men and women but did not close it, because other inputs still carry gender. | How well it ranks risky applicants above safe ones ([ROC-AUC](https://github.com/Iliya-Valizadeh/credit-risk-scorecard/blob/main/docs/glossary.md#roc-auc)): 0.790 (interval 0.784 to 0.796) for a LightGBM and CatBoost blend, up from 0.769 for my first version and 0.752 for logistic regression |
| [nyc-rideshare-congestion](https://github.com/Iliya-Valizadeh/nyc-rideshare-congestion) | Asks whether New York's congestion toll, which began on January 5, 2025, changed Uber and Lyft trips into lower Manhattan, compared with trips into other zones. It runs a tested pipeline over the public NYC TLC trip data. | The same comparison already showed a fall in 2024, before any toll, so trips into the zone were slipping already. Taking that slide out leaves a small fall that the data cannot tell from no change. | Trips into the zone fell 6.7% more than into the comparison zones in 2025, but 5.4% in 2024, with no toll. With that earlier slide taken out, the fall is 1.4% (95% interval 2.7% lower to 0.2% higher) |
| [bank-filings-rag](https://github.com/Iliya-Valizadeh/bank-filings-rag) | Answers questions about the annual reports of RBC, TD and BMO and names the page each answer came from. The text is turned into vectors on my own machine, not sent to a hosted service. | The model that turns text into vectors reads only the start of a page, so it missed most of each one. Short pieces, plus a second model that reorders the results, found the right page far more often. | How often the right page is in the top five ([hit@5](https://github.com/Iliya-Valizadeh/bank-filings-rag/blob/main/docs/glossary.md#hit5)): 0.83 (interval 0.76 to 0.89) on 131 test questions, up from 0.61 with whole pages. A script checked every question against the reports, and I checked 12 by hand |
| [bank-var-backtest](https://github.com/Iliya-Valizadeh/bank-var-backtest) | Daily value at risk for six Canadian bank stocks, with and without a Canada bond, tested against the losses that followed. Four models, 2012 to 2026. | The simple normal model breaks its own limit far more often than it should. A GARCH-filtered model avoids bunched misses and red-zone windows, but its miss count is still above what a 99% VaR allows. | Over the whole test period, a 99% VaR should be exceeded about 37.4 times. For the bank stocks, historical simulation was exceeded 55 times, a normal model 97, and a GARCH-filtered model 50 |
| [pillar3-pd-backtest](https://github.com/Iliya-Valizadeh/pillar3-pd-backtest) | Tests the default rates that five big Canadian banks predicted for each group of retail borrowers against the defaults they later reported, using public Pillar 3 table CR9. | Many bands look too optimistic, yet most portfolios had fewer defaults than predicted overall. The red bands sit inside portfolios that are conservative in total. It does not rank the banks. | Fiscal 2025, 146 retail PD bands tested: 24 red and 4 amber, against about 7.3 expected by chance if every PD were right. Defaults are not independent, so the chance count is really higher. In 20 of 23 portfolios, defaults came in below the PDs |
| [loan-vintage-monitor](https://github.com/Iliya-Valizadeh/loan-vintage-monitor) | Trains a scorecard and a LightGBM model on LendingClub loans issued up to 2012, tests them on loans from 2014 and 2015, and tracks how the scores and the loans drift each quarter. | LightGBM looked better in time and no better out of time. ROC-AUC and the score drift stayed calm, but the calibration slipped, so those two would not have raised an alarm. | Out of time, ROC-AUC is 0.638 for the scorecard and 0.639 for LightGBM, against 0.660 and 0.679 in time. The gap between the models tops out at 0.0026, below the bar my plan set for using LightGBM |
| [second-look](https://github.com/Iliya-Valizadeh/second-look) | Reads a bank or card statement in your browser and flags charges worth a second look: subscriptions, price rises, double charges and odd spending. Each flag comes with one plain sentence. | It failed the bar I set before I saw any result. After two fixes, two checks still fall short, including the share of recurring flags that are right. The repo reports that instead of moving the bar. | Share of planted recurring charges it finds ([recall](https://github.com/Iliya-Valizadeh/second-look/blob/main/docs/glossary.md#recall)), on synthetic statements only: 0.9588 (95% interval 0.9467 to 0.9695), against 0.7772 for a simple baseline |
| [household-credit-stress](https://github.com/Iliya-Valizadeh/household-credit-stress) | Reads Canadian mortgage rates, jobless rates and mortgage arrears by region, forecasts next month's arrears, and grades its own forecasts in public once the real numbers come out. It refreshes every week. | The model does not beat the simplest baseline. Its shortfall sits mainly in March 2020 to December 2021, when payment deferrals held arrears down. | One month ahead, the model's test error is 0.73 basis points against 0.70 for the AR(1) baseline. The gap is 0.03 (interval -0.01 to 0.12), so there is no clear difference |

## Newer work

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
