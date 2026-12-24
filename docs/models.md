# My models, listed the way a bank has to

From May 1, 2027, OSFI, Canada's bank regulator, expects every bank to keep a list of its models:
what each one is for, how risky it is, how it was tested and what is wrong with it. The rule is
[Guideline E-23](https://www.osfi-bsif.gc.ca/en/guidance/guidance-library/guideline-e-23-model-risk-management-2027).
This is my own list in that form. These are student projects on public data. No bank uses them.

| ID | Model | Risk if wrong | How it was tested | Main limit | Status |
|---|---|---|---|---|---|
| M1 | [Daily loss limit](https://github.com/Iliya-Valizadeh/bank-var-backtest) for seven assets | High | 4,613 past days. Losses passed the limit 61 times and 46 were expected | Too many misses, so the limit is a bit low | Runs every weekday |
| M2 | [Trading desk with options and credit](https://github.com/Iliya-Valizadeh/bank-var-backtest) | High | 4,604 past days. 44 misses, 46 expected. R gets the same numbers | One price source | Rerun by hand |
| M3 | [Credit score](https://github.com/Iliya-Valizadeh/credit-risk-scorecard) for loan applicants | High | 61,503 applicants it had not seen | The data has no dates, so it was not tested on later years | Finished |
| M4 | [Money to set aside for loan losses](https://github.com/Iliya-Valizadeh/sba-loan-losses) | High | Ten later years, scored once | It asked for $10.1 billion and $7.0 billion was lost | Do not use the level |
| M5 | [Losses in a recession](https://github.com/Iliya-Valizadeh/sba-loan-losses) | High | Three versions failed. This one was picked after | No clean test yet | Example only |
| M6 | [Mortgage arrears forecast](https://github.com/Iliya-Valizadeh/household-credit-stress) | Medium | Published before the real number, then scored | A simpler rule is as good | Runs with each release |
| M7 | [Store sales forecast](https://github.com/Iliya-Valizadeh/retail-demand-forecast) | Medium | 350 series. Missed by 5.67%, a simple rule by 7.01% | On some single series the simple rule wins | Runs every month |
| M8 | [Agent that checks prices](https://github.com/Iliya-Valizadeh/bank-var-backtest/blob/main/docs/data_agent.md) | Medium | 48 planted cases. Found 27 of 35 errors with 1 false alarm | Misses single wrong prices | Test only |
| M9 | [Loss limit taught by 64 markets](https://github.com/Iliya-Valizadeh/bank-var-backtest/blob/main/docs/study_results.md) | High | 4,321 days it had not seen, scored once. Its loss was 5.1% lower than GARCH's | The lead comes from rough years. In 2022 it was level | Runs every weekday beside M1 |

## How I rate the risk

High means the answer would decide money or a person's loan. Medium means it would change a
plan or a check that someone still reads. I left out models that only sort or search text.

## The same for all of them

- Owner and developer: Iliya Valizadeh. All were built here and none was bought.
- Reviewer and approver: nobody. I tested my own work, and a bank needs someone else to do
  that. This is the biggest gap in the list.
- Version: the latest commit in each repo.
- Data: all public. Each repo names its source.
- Allowed use: learning and examples. Not for lending, trading or capital.

## What happened when one failed

M4 set aside too much, because it remembered 2008. I kept the result and wrote it down.
M5 was built to fix that. Its first three versions also failed, and
[the plan](https://github.com/Iliya-Valizadeh/sba-loan-losses/blob/master/docs/stress_test_plan.md)
shows each one in order. M4 stays on the list with a warning, because a bank has to know which
models it should not trust.
