# Portuguese credit data (BPstat)

Overdue loans and interest rates of Portuguese companies, using public data from Banco de Portugal (BPstat), analysed with Python and SQL. A monthly update script downloads the data, checks it and explains the change in the last month. A Power BI dashboard is in progress.

## Data

Monthly series for non-financial corporations from the [BPstat](https://bpstat.bportugal.pt) public API (no login needed):

| Series | BPstat code | Period |
|---|---|---|
| Overdue loan ratio, total | 12525532 | Jan 1998 – Oct 2026 |
| Overdue loan ratio, manufacturing | 12586985 | Dec 2002 – Oct 2026 |
| Overdue loan ratio, construction and real estate | 12632076 | Jan 1998 – Oct 2026 |
| Overdue loan ratio, wholesale and retail trade | 12556382 | Jan 1998 – Oct 2026 |
| Overdue loan ratio, accommodation and food services | 12556384 | Jan 1998 – Oct 2026 |
| Interest rate on new loans | 12533748 | Jan 2003 – Oct 2026 |
| Overdue loans (€ million) | 12528879 | Jan 1998 – Oct 2026 |
| Total loans (€ million) | 12529361 | Dec 1979 – Oct 2026 (used from Jan 1998) |
| Write-offs of loans (€ million) | 12525524 | Jan 1998 – Oct 2026 |

The data were retrieved on 3 December 2026 and checked again on 4 December 2026, with no revisions.

## Notebooks

1. `01_explorar_bpstat.ipynb` – downloads the series with Python (requests and pandas), plots them, describes the main changes, checks whether the fall in the overdue loan ratio came from overdue loans, total loans or write-offs, and saves the data as CSV files in `data/`.
2. `02_sql_queries.ipynb` – loads the CSV files into a SQLite database and queries it with SQL (GROUP BY, JOIN and CASE WHEN).
3. `03_monthly_change.ipynb` – splits each monthly change in the overdue loan ratio into the part due to overdue loans and the part due to total loans, lists the largest changes and compares them with write-offs.
4. `04_data_checks.ipynb` – checks the data files for missing months, duplicated dates, missing and negative values, large monthly jumps and revisions by Banco de Portugal.

## Monthly update

`monthly_update.py` repeats the monthly work in one step, using the functions in `credit.py`. It:

1. downloads the nine series from BPstat
2. checks them, and stops without saving if a month is missing or a date is duplicated
3. counts the months that Banco de Portugal revised or added since the last update
4. splits the change in the overdue loan ratio in the last month into its two parts
5. saves the data in `data/` and a short report in `reports/` (for example, `reports/report_2026-10.txt`)

`test_credit.py` tests three of these functions on small made-up examples, with pytest.

## Main findings

- The overdue loan ratio of Portuguese companies rose from a low of 1.5% (December 2006 and December 2007) to 16.2% (five months between October 2015 and November 2016), and stood at 1.9% in October 2026.
- The ratio fell because overdue loans fell, not because total loans fell. From October 2015 to October 2026, overdue loans fell by 89.4%, from €13,581 million to €1,443 million, while total loans fell by only 7.6%.
- Over the same period, banks wrote off €17,027 million of loans to companies, more than the €12,138 million fall in overdue loans. A large part of the fall is therefore likely to reflect write-offs rather than repayments.
- The seven largest monthly changes in the ratio are all falls in November or December. In December 2015, 2016 and 2018 and in November 2019, write-offs were close to the fall in overdue loans. In December 2010, 2012 and 2017 they were much smaller, so most of the fall came from other movements that these data do not identify.
- Construction and real estate was the most affected sector, with an average of 26.3% in 2013–2017, and is the only sector still above its 2003–2007 level.
- The ratio peaked when the interest rate on new loans had already fallen to between 3.01% and 3.74%, so the two series show no simple, immediate link.
- The data checks found no missing months or duplicated dates. They found one negative write-off (–€11.5 million in February 2025) and a 6.4% fall in total loans in December 2014 with almost no change in the ratio, so comparisons of total loans across that month need care.

## How to run

Tested with Python 3.12.

```
git clone https://github.com/anajorgesousa/portugal-credit-bpstat.git
cd portugal-credit-bpstat
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Then run the notebooks in order (01 to 04), for example in VS Code with the Jupyter extension.

To update the data and write the report for the last month:

```
python monthly_update.py
```

To run the tests:

```
pytest
```

## Status

Work in progress. Next step: a Power BI dashboard built on the CSV files.

## Licence

MIT License (see `LICENSE`).
