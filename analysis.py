import sqlite3
from pathlib import Path

import pandas as pd


def load_transactions(paths):
    frames = [pd.read_csv(path) for path in paths]
    return pd.concat(frames, ignore_index=True)


def clean_transactions(df):
    result = df.copy()
    result.columns = [column.strip().lower().replace(" ", "_") for column in result.columns]
    result["transaction_date"] = pd.to_datetime(result["transaction_date"], dayfirst=True, errors="coerce")
    numeric_columns = ["quantity", "unit_price", "discount"]
    for column in numeric_columns:
        result[column] = pd.to_numeric(result[column], errors="coerce").fillna(0)
    result = result.dropna(subset=["transaction_id", "transaction_date", "product_category", "region"])
    result = result.drop_duplicates(subset=["transaction_id"], keep="last")
    result["revenue"] = result["quantity"] * result["unit_price"] * (1 - result["discount"] / 100)
    return result


def load_cleaned_database(df, database_path):
    Path(database_path).parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(database_path)
    df.to_sql("transactions", connection, if_exists="replace", index=False)
    connection.close()


def query_monthly_revenue(database_path):
    query = """
        SELECT strftime('%Y-%m', transaction_date) AS month,
               SUM(revenue) AS revenue
        FROM transactions
        GROUP BY month
        ORDER BY month
    """
    return pd.read_sql_query(query, sqlite3.connect(database_path))


def query_top_categories(database_path, limit=5):
    query = """
        SELECT product_category, SUM(revenue) AS revenue, SUM(quantity) AS units_sold
        FROM transactions
        GROUP BY product_category
        ORDER BY revenue DESC
        LIMIT ?
    """
    return pd.read_sql_query(query, sqlite3.connect(database_path), params=(limit,))


def query_regional_volumes(database_path):
    query = """
        SELECT region, COUNT(*) AS orders, SUM(quantity) AS units_sold, SUM(revenue) AS revenue
        FROM transactions
        GROUP BY region
        ORDER BY revenue DESC
    """
    return pd.read_sql_query(query, sqlite3.connect(database_path))
