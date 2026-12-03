# Portuguese credit data (BPstat)

Overdue loans and interest rates of Portuguese companies, using public data from Banco de Portugal (BPstat), analysed with Python and SQL. A Power BI dashboard is in progress.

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

The data were retrieved on 3 December 2026.

## Notebooks

1. `01_explorar_bpstat.ipynb` – downloads the series with Python (requests and pandas), plots them, describes the main changes, checks whether the fall in the overdue loan ratio came from overdue loans, total loans or write-offs, and saves the data as CSV files in `data/`.
2. `02_sql_queries.ipynb` – loads the CSV files into a SQLite database and queries it with SQL (GROUP BY, JOIN and CASE WHEN).

## Main findings

- The overdue loan ratio of Portuguese companies rose from a low of 1.5% (December 2006 and December 2007) to 16.2% (five months between October 2015 and November 2016), and stood at 1.9% in October 2026.
- The ratio fell because overdue loans fell, not because total loans fell. From October 2015 to October 2026, overdue loans fell by 89.4%, from €13,581 million to €1,443 million, while total loans fell by only 7.6%.
- Over the same period, banks wrote off €17,027 million of loans to companies, more than the €12,138 million fall in overdue loans. A large part of the fall is therefore likely to reflect write-offs rather than repayments.
- Construction and real estate was the most affected sector, with an average of 26.3% in 2013–2017, and is the only sector still above its 2003–2007 level.
- The ratio peaked when the interest rate on new loans had already fallen to between 3.01% and 3.74%, so the two series show no simple, immediate link.

## How to run

Tested with Python 3.12.

```
git clone https://github.com/anajorgesousa/portugal-credit-bpstat.git
cd portugal-credit-bpstat
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Then run the notebooks in order (01, then 02), for example in VS Code with the Jupyter extension.

## Status

Work in progress. Next step: a Power BI dashboard built on the CSV files.

## Licence

MIT License (see `LICENSE`).
