"""Monthly update: download the data, check it, explain the change in the last month and save."""

from datetime import date
from pathlib import Path

import pandas as pd

from credit import check_data, compare_with_saved, download_data, month_report, split_change

DATA = Path("data")
REPORTS = Path("reports")


def main():
    tables = download_data()

    checks = pd.DataFrame({name: check_data(table) for name, table in tables.items()}).T
    print(checks.to_string())
    if checks["missing_months"].sum() + checks["duplicated_dates"].sum() > 0:
        raise SystemExit("Missing months or duplicated dates: the files were not saved.")

    lines = [f"Monthly update run on {date.today():%d %B %Y}", "", "Months changed or new since the last update:"]
    for name, new in tables.items():
        saved = pd.read_csv(DATA / f"{name}.csv", parse_dates=["date"], index_col="date")
        for column in new.columns:
            result = compare_with_saved(saved[column], new[column])
            lines.append(f"  {column}: {len(result)}")

    changes = split_change(tables["loans_and_write_offs"])
    last_month = changes.index.max()
    lines += ["", month_report(changes, last_month)]
    report = "\n".join(lines)
    print(report)

    for name, table in tables.items():
        table.to_csv(DATA / f"{name}.csv", index_label="date")
    REPORTS.mkdir(exist_ok=True)
    (REPORTS / f"report_{last_month:%Y-%m}.txt").write_text(report + "\n")


if __name__ == "__main__":
    main()
