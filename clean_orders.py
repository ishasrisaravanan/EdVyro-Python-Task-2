"""Clean the messy orders export (EdVyro Python Task 2).

    python clean_orders.py data/messy-orders-sample.csv orders_clean.csv

One function per fix. The functions work on single values so they are easy to test;
clean() applies them to the whole table with pandas.
"""
import datetime
import sys

import pandas as pd

STATUS = {
    # TODO: map every spelling you find to one of: Delivered, Shipped, Cancelled, Returned
}


def parse_order_date(text):
    """Return a datetime.date. Accept 2026-08-04, 17/08/2026 (day first) and 15 Aug 2026. Return None if unreadable."""
    raise NotImplementedError


def clean_city(text):
    """Trim spaces and use one spelling: '  LUCKNOW ' -> 'Lucknow'."""
    raise NotImplementedError


def clean_price(text):
    """'Rs-sign 1,899' style text -> 1899 (int). Remove the rupee sign, commas and spaces."""
    raise NotImplementedError


def clean_quantity(value):
    """'3' -> 3. Blank -> None. Do not guess missing quantities; report them instead."""
    raise NotImplementedError


def normalise_status(text):
    """'canceled', 'Cancelled' -> 'Cancelled'; 'DELIVERED' -> 'Delivered'."""
    raise NotImplementedError


def clean(df):
    """Return (clean_df, report). report is a dict with the numbers for the cleaning report."""
    report = {"rows_before": len(df)}
    # TODO: count problems BEFORE fixing them (date formats, city spellings, price formats, blank quantities, status spellings, duplicates)
    # TODO: drop exact duplicate rows
    # TODO: apply each function to its column (Series.map)
    # TODO: add a revenue column = quantity * unit_price (missing when quantity is missing)
    report["rows_after"] = len(df)
    return df, report


def revenue_by_city(df):
    """Revenue for Delivered orders only, by city, largest first. Rows with no quantity are left out (say how many)."""
    raise NotImplementedError


def main(src, out):
    raw = pd.read_csv(src, dtype=str, keep_default_na=False)
    df, report = clean(raw)
    df.to_csv(out, index=False)
    print("Cleaning report")
    for key, value in report.items():
        print(f"  {key}: {value}")
    print(revenue_by_city(df))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
