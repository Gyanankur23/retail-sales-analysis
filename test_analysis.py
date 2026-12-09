import pandas as pd

from analysis import clean_transactions, query_monthly_revenue, query_regional_volumes, query_top_categories, load_cleaned_database


def sample_frame():
    return pd.DataFrame([
        {"Transaction ID": "T1", "Transaction Date": "01/02/2025", "Product Category": "Electronics", "Region": "North", "Quantity": "2", "Unit Price": "100", "Discount": "10"},
        {"Transaction ID": "T1", "Transaction Date": "02/02/2025", "Product Category": "Electronics", "Region": "North", "Quantity": "1", "Unit Price": "100", "Discount": "0"},
        {"Transaction ID": "T2", "Transaction Date": "03/02/2025", "Product Category": "Books", "Region": "South", "Quantity": "3", "Unit Price": "20", "Discount": "5"},
    ])


def test_cleaning_normalizes_columns_and_calculates_revenue():
    cleaned = clean_transactions(sample_frame())
    assert len(cleaned) == 2
    assert cleaned.iloc[0]["revenue"] == 100


def test_sql_reports(tmp_path):
    cleaned = clean_transactions(sample_frame())
    database = tmp_path / "test.db"
    load_cleaned_database(cleaned, database)
    assert query_monthly_revenue(database).iloc[0]["month"] == "2025-02"
    assert query_top_categories(database).iloc[0]["product_category"] == "Electronics"
    assert query_regional_volumes(database).iloc[0]["region"] == "North"
