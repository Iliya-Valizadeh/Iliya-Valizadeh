# Iliya Valizadeh

**I publish forecasts before the real numbers come out, then score them where anyone can check.**

My October 2026 forecast for Canadian home improvement stores came within 0.3% of the
real number. I posted it the day before Statistics Canada released the figure. It came from a
simple seasonal rule, because my bigger model does worse on that one series. Another
2,100 forecasts for 350 retail series are public now, along with 48 for mortgage
arrears. Each one gets checked when its month arrives. On December 22, 2026 I also started
publishing a daily 99% Value at Risk (VaR), a loss limit, for a book of stocks, bonds,
currencies and commodities before the market opens.

I work this way because a business has to plan before it knows the answer. The dates are
in git, so I cannot change a guess afterwards without it showing.

It is still early. One month of store sales and 16 arrears forecasts are scored so far,
and the daily market record has only just begun.

- [Store sales record, every store type and province](https://github.com/Iliya-Valizadeh/retail-demand-forecast/blob/main/published_all_series.csv)
- [Mortgage arrears record](https://github.com/Iliya-Valizadeh/household-credit-stress/blob/main/ledger/forecasts.csv)
- [Daily market risk record](https://github.com/Iliya-Valizadeh/bank-var-backtest/tree/main/reports/live)

## Start with these six

### [Market risk models](https://github.com/Iliya-Valizadeh/bank-var-backtest)

Prices a sold S&P 500 option, a swap and a currency forward, then tests four VaR models on 4,604 days. Losses passed the delta model's limit 167 times, against 46 expected. Full revaluation, which prices every position again, brought that to 44, which passes the Kupiec test but not Christoffersen's, because the losses still come in groups. It also works out the capital that OSFI, Canada's bank regulator, would ask for and the loss in the Fed's 2026 market shock. R gets the same capital.

I also taught one model on 64 markets and tested it against GARCH, the usual model. The test plan was public first and the test ran once, on 2010 to 2026. The loss was 5.1% lower.

### [Store sales forecasts](https://github.com/Iliya-Valizadeh/retail-demand-forecast)

What a store chain needs to plan the next six months. In past data, one shared model missed by 5.67% on average over 350 series, against 7.01% for repeating last year's month. Built with BigQuery, Dataform and a tested Airflow job.

### [Product search](https://github.com/Iliya-Valizadeh/retail-search-ranking)

[Try it in your browser](https://iliya-valizadeh.github.io/retail-search-ranking/?q=drill%20without%20battery). Type "drill without battery" and my model shows drills, while keyword match shows a chainsaw. I trained a small transformer on real shopping searches. It scored 12% better than keyword match on 4,956 searches it had never seen.

### [Credit risk scorecard](https://github.com/Iliya-Valizadeh/credit-risk-scorecard)

Ranks loan applicants by risk and turns the score into a real probability. I saved my final choice in git before I looked at the test results.

### [Default forecasts of Canadian banks](https://github.com/Iliya-Valizadeh/pillar3-pd-backtest)

Checks the probability of default (PD) that five Canadian banks gave each group of borrowers against the defaults that followed. It covers 146 retail and 125 business PD bands, all from public Pillar 3 reports.

### [Bank report question answering](https://github.com/Iliya-Valizadeh/bank-filings-rag)

Ask about an annual report from RBC, TD or BMO and see the page behind the answer. I ran 126 lookalike questions to fool it and none got a wrong checked answer.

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

| Project | What it is | Most interesting finding | Headline number |
|---|---|---|---|
| [retail-demand-forecast](https://github.com/Iliya-Valizadeh/retail-demand-forecast) | Forecasts monthly store sales in Canada for every store type and province with full Statistics Canada data. Each forecast is posted before the real number comes out and scored after. Built with BigQuery ML, Dataform SQL and a tested Airflow job. | One shared model beat the plain "same month last year" rule on most series in past data. It lost on home improvement stores, so that forecast still uses the plain rule. | My October 2026 home improvement forecast came within 0.3% of the real number. 2,100 more forecasts for 350 series are posted and waiting for their month |
| [retail-search-ranking](https://github.com/Iliya-Valizadeh/retail-search-ranking) | Puts the products a shopper means on top. I trained a small transformer on real shopping searches, and it runs inside a web page. | It helps most on searches that say "not" or "without". Keyword match answers "drill without battery" with a chainsaw. | Scored 12% better than keyword match on 4,956 searches it had never seen. [Try it](https://iliya-valizadeh.github.io/retail-search-ranking/?q=drill%20without%20battery) |
| [promo-uplift](https://github.com/Iliya-Valizadeh/promo-uplift) | Finds the people an ad really changes, from real ad tests on 14 million people. Built with XGBoost. | Picking the likely visitors works about as well as the harder method at this budget. | The right 30% of people brought 96% of the extra visits |
| [customer-value](https://github.com/Iliya-Valizadeh/customer-value) | Shows an online store which customers will matter most in the next six months, with tested SQL tables. | One line of SQL did as well as a model. The file also counts nine days twice, which makes December 2010 look 53% bigger than it was. | 20% of customers made 76% of the next six months of sales to existing customers |
| [credit-risk-scorecard](https://github.com/Iliya-Valizadeh/credit-risk-scorecard) | A model that ranks loan applicants by the risk that they miss payments, then turns that score into a probability. It uses the public Home Credit data from Kaggle. | I weighted the rare class, and the raw probabilities came out far too high. A check without the weighting shows it barely moved the ranking, and that model was already calibrated, so the weighting was not needed. Training again without the loan's own interest rate cost very little, so the score does not rest on a price the lender set. Taking gender out of the model narrowed the gap in declines between men and women but did not close it, because other inputs still carry gender. | How well it ranks risky applicants above safe ones ([ROC-AUC](https://github.com/Iliya-Valizadeh/credit-risk-scorecard/blob/main/docs/glossary.md#roc-auc)): 0.802 (interval 0.796 to 0.808) with each person's full loan history, up from 0.790 for version 2 and 0.769 for my first version. One LightGBM without the loan's own rate, payment or length still reaches 0.799 |
| [nyc-rideshare-congestion](https://github.com/Iliya-Valizadeh/nyc-rideshare-congestion) | Asks whether New York's congestion toll, which began on January 5, 2025, changed Uber and Lyft trips into lower Manhattan, compared with trips into other zones. It runs a tested pipeline over the public NYC TLC trip data. | The same comparison already showed a fall in 2024, before any toll, so trips into the zone were slipping already. Taking that slide out leaves a small fall that the data cannot tell from no change. | Trips into the zone fell 6.7% more than into the comparison zones in 2025, but 5.4% in 2024, with no toll. With that earlier slide taken out, the fall is 1.4% (95% interval 2.7% lower to 0.2% higher) |
| [bank-filings-rag](https://github.com/Iliya-Valizadeh/bank-filings-rag) | Answers questions about the annual reports of RBC, TD and BMO and shows the page behind each answer. | It was never fooled by a lookalike question. The year, the measure and the division all have to match before it calls an answer checked. | It finds the right page in its top five for 84% of 131 test questions, up from 61%. I also ran 126 lookalike questions and none got a wrong checked answer. A script checked every question against the reports, and I checked 12 by hand |
| [bank-var-backtest](https://github.com/Iliya-Valizadeh/bank-var-backtest) | Prices a sold S&P 500 option, a swap and a currency forward each day and tests four Value at Risk models on the book. A second book of stocks, a bond, currencies, gold and commodities gets a new 99% limit every weekday before the market opens. | A model that only looks at delta misses most of the risk in the option. Pricing the whole book again fixes the count, but the bad days still bunch together. A US dollar price feed was also a day late, and fixing it changed which models pass on the second book. | On the options book, over 4,604 days, a 99% limit should be broken about 46 times. The delta model broke it 167 times and full pricing 44. On the second book the GARCH model broke it 61 times and a simple normal model 104 |
| [pillar3-pd-backtest](https://github.com/Iliya-Valizadeh/pillar3-pd-backtest) | Tests the default rates that five big Canadian banks predicted for each group of borrowers, retail and business, against the defaults they later reported, using public Pillar 3 table CR9. | Many retail bands look too optimistic, yet most portfolios had fewer defaults than predicted overall. The red bands sit inside portfolios that are conservative in total. It does not rank the banks. | Fiscal 2025, 146 retail PD bands tested: 24 red and 4 amber, against about 7.3 expected by chance if every PD were right. Defaults are not independent, so the chance count is really higher. In 20 of 23 portfolios, defaults came in below the PDs. Of 125 business bands, 124 are green |
| [loan-vintage-monitor](https://github.com/Iliya-Valizadeh/loan-vintage-monitor) | Trains a scorecard and a LightGBM model on LendingClub loans issued up to 2012, tests them on loans from 2014 and 2015, and tracks how the scores and the loans drift each quarter. | LightGBM looked better in time and no better out of time. ROC-AUC and the score drift stayed calm, but the calibration slipped, so those two would not have raised an alarm. A standard test flagged most quarters. It flagged none once I allowed for loans that default together, the way Basel's capital formula does. | Out of time, ROC-AUC is 0.638 for the scorecard and 0.639 for LightGBM, against 0.660 and 0.679 in time. The gap between the models tops out at 0.0026, below the bar my plan set for using LightGBM |
| [second-look](https://github.com/Iliya-Valizadeh/second-look) | Reads a bank or card statement in your browser and flags charges worth a second look: subscriptions, price rises, double charges and odd spending. Each flag comes with one plain sentence. | It failed the bar I set before I saw any result. After two fixes, two checks still fall short, including the share of recurring flags that are right. The repo reports that instead of moving the bar. | Share of planted recurring charges it finds ([recall](https://github.com/Iliya-Valizadeh/second-look/blob/main/docs/glossary.md#recall)), on synthetic statements only: 0.9588 (95% interval 0.9467 to 0.9695), against 0.7772 for a simple baseline |
| [household-credit-stress](https://github.com/Iliya-Valizadeh/household-credit-stress) | Reads Canadian mortgage rates, jobless rates and mortgage arrears by region, forecasts next month's arrears, and grades its own forecasts in public once the real numbers come out. It refreshes every week. | The model does not beat the simplest baseline. Its shortfall sits mainly in March 2020 to December 2021, when payment deferrals held arrears down. | One month ahead, the model's test error is 0.73 basis points against 0.70 for the AR(1) baseline. The gap is 0.03 (interval -0.01 to 0.12), so there is no clear difference |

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
