"""Functions for the monthly update of the BPstat credit data."""

import pandas as pd
import requests

BASE = "https://bpstat.bportugal.pt/data/v1"
LOANS_DATASET = "d5bf6198a39f1e77b0d14dda97103de0"
SECTOR_DATASET = "ba65c6db55bff7474d7811dbf5df560f"
RATE_DATASET = "9ab0b6dd481ff9d0a79aeca89363b9ec"


def get_series(dataset, series, domain=19):
    """Download one BPstat series as a pandas Series indexed by date."""
    url = f"{BASE}/domains/{domain}/datasets/{dataset}/?lang=EN&series_ids={series}"
    data = requests.get(url, timeout=30).json()
    dates = list(data["dimension"]["reference_date"]["category"]["index"])
    values = data["value"]
    return pd.Series(values, index=pd.to_datetime(dates))


def download_data():
    """Download the three tables that are saved in the data folder."""
    sectors = pd.DataFrame({
        "total": get_series(LOANS_DATASET, 12525532),
        "manufacturing": get_series(SECTOR_DATASET, 12586985),
        "construction_real_estate": get_series(SECTOR_DATASET, 12632076),
        "trade": get_series(SECTOR_DATASET, 12556382),
        "accommodation_food": get_series(SECTOR_DATASET, 12556384),
    })
    rate = pd.DataFrame({
        "interest_rate": get_series(RATE_DATASET, 12533748, domain=21),
    })
    loans = pd.DataFrame({
        "overdue_loans": get_series(LOANS_DATASET, 12528879),
        "total_loans": get_series(LOANS_DATASET, 12529361),
    }).dropna()
    loans["write_offs"] = get_series(LOANS_DATASET, 12525524)
    return {
        "overdue_ratio_by_sector": sectors,
        "interest_rate_new_loans": rate,
        "loans_and_write_offs": loans,
    }


def check_data(data):
    """Basic quality checks on a table of monthly data."""
    all_months = pd.date_range(data.index.min(), data.index.max(), freq="ME")
    return {
        "rows": len(data),
        "first_month": data.index.min().date(),
        "last_month": data.index.max().date(),
        "missing_months": len(all_months.difference(data.index)),
        "duplicated_dates": data.index.duplicated().sum(),
        "missing_values": data.isna().sum().sum(),
        "negative_values": (data < 0).sum().sum(),
    }


def compare_with_saved(saved, new):
    """Months in which the new download differs from the saved data, and months not yet saved."""
    new = new[new.index >= saved.index.min()]
    both = pd.DataFrame({"saved": saved, "new": new})
    changed = (both["saved"] - both["new"]).abs() > 0.001
    not_saved = both["saved"].isna() & both["new"].notna()
    return both[changed | not_saved]


def split_change(data):
    """Split the monthly change in the overdue loan ratio into two parts."""
    overdue = data["overdue_loans"]
    total = data["total_loans"]
    result = pd.DataFrame(index=data.index)
    result["ratio"] = overdue / total * 100
    result["change"] = result["ratio"].diff()
    result["overdue_part"] = overdue.diff() / total * 100
    result["total_part"] = overdue.shift() * (1 / total - 1 / total.shift()) * 100
    return result


def month_report(changes, month):
    """Write a short report on the change in the overdue loan ratio in one month."""
    row = changes.loc[month]
    date = row.name.strftime("%B %Y")
    direction = "rose" if row["change"] > 0 else "fell"
    return (
        f"In {date} the overdue loan ratio {direction} by {abs(row['change']):.3f} percentage points, "
        f"to {row['ratio']:.2f}%.\n"
        f"The change in overdue loans contributed {row['overdue_part']:+.3f} points "
        f"and the change in total loans {row['total_part']:+.3f} points."
    )
