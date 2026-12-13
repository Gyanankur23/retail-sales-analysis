# Retail Sales Data Analysis and Reporting

This project cleans multi-month retail transaction CSV files, loads the result into SQLite, and generates revenue, category, and regional reports using SQL.

**Project completion:** February 2025

## Features

- Normalizes column names and date formats
- Converts numeric values safely and handles invalid dates
- Removes incomplete records and duplicate transaction IDs
- Calculates discounted revenue per transaction
- Produces monthly revenue, top product categories, and regional order-volume reports
- Exports cleaned data and reports to CSV and Excel

## Requirements

Python 3.11 or newer is recommended.

```powershell
python -m venv .venv 
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Usage

```powershell
python main.py data\january.csv data\february.csv --database retail_sales.db --output reports
```

Expected input columns include transaction ID, transaction date, product category, region, quantity, unit price, and discount. Date formats such as `DD/MM/YYYY` are supported.

## Tests

```powershell
pytest
```

## Project structure

- `analysis.py`: cleaning and SQL report functions
- `main.py`: command-line workflow
- `test_analysis.py`: data-cleaning and SQL tests
