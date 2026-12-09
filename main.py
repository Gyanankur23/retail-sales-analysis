import argparse
from pathlib import Path

import pandas as pd

from analysis import clean_transactions, load_cleaned_database, load_transactions, query_monthly_revenue, query_regional_volumes, query_top_categories


def main():
    parser = argparse.ArgumentParser(description="Clean retail CSV files, load SQLite, and generate reports.")
    parser.add_argument("inputs", nargs="+", type=Path, help="One or more retail transaction CSV files")
    parser.add_argument("--database", type=Path, default=Path("retail_sales.db"))
    parser.add_argument("--output", type=Path, default=Path("reports"))
    args = parser.parse_args()

    raw = load_transactions(args.inputs)
    cleaned = clean_transactions(raw)
    load_cleaned_database(cleaned, args.database)
    args.output.mkdir(parents=True, exist_ok=True)

    query_monthly_revenue(args.database).to_csv(args.output / "monthly_revenue.csv", index=False)
    query_top_categories(args.database).to_csv(args.output / "top_categories.csv", index=False)
    query_regional_volumes(args.database).to_csv(args.output / "regional_volumes.csv", index=False)
    cleaned.to_excel(args.output / "cleaned_transactions.xlsx", index=False)


if __name__ == "__main__":
    main()
