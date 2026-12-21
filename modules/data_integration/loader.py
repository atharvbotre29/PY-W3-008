
from pathlib import Path
import pandas as pd


# Get the main project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Dataset paths
PRODUCTS_FILE = BASE_DIR / "data" / "raw" / "products.csv"
SALES_FILE = BASE_DIR / "data" / "raw" / "historical_sales.csv"


def load_data():

    # Check whether dataset files exist
    if not PRODUCTS_FILE.exists():
        raise FileNotFoundError("Products dataset not found.")

    if not SALES_FILE.exists():
        raise FileNotFoundError("Sales dataset not found.")

    # Load CSV files
    products = pd.read_csv(PRODUCTS_FILE)
    sales = pd.read_csv(SALES_FILE, parse_dates=["date"])

    # Required columns
    product_columns = [
        "product_id", "product_name", "category",
        "supplier_id", "unit_cost", "selling_price",
        "current_stock", "reorder_level", "lead_time_days"
    ]

    sales_columns = [
        "date", "product_id", "quantity_sold"
    ]

    # Validate required columns
    if not set(product_columns).issubset(products.columns):
        raise ValueError("Products dataset has missing columns.")

    if not set(sales_columns).issubset(sales.columns):
        raise ValueError("Sales dataset has missing columns.")

    # Validate missing values
    if products[product_columns].isnull().any().any():
        raise ValueError("Missing values found in products dataset.")

    if sales[sales_columns].isnull().any().any():
        raise ValueError("Missing values found in sales dataset.")

    
    # Check duplicate product IDs
    if products["product_id"].duplicated().any():
        raise ValueError("Duplicate product IDs found.")

    # Check duplicate sales records
    if sales.duplicated(["date", "product_id"]).any():
        raise ValueError("Duplicate sales records found.")

    # Check invalid product values
    if (
        (products["unit_cost"] < 0).any()
        or (products["selling_price"] < 0).any()
        or (products["current_stock"] < 0).any()
        or (products["reorder_level"] < 0).any()
        or (products["lead_time_days"] < 0).any()
    ):
        raise ValueError("Invalid negative product values found.")

    # Check invalid sales quantities
    if (sales["quantity_sold"] < 0).any():
        raise ValueError("Negative sales quantities found.")

    # Check sales records with unknown products
    unknown_products = set(sales["product_id"]) - set(products["product_id"])

    if unknown_products:
        raise ValueError(f"Unknown product IDs found: {unknown_products}")

    print("Data loaded successfully!")
    print("Data validation completed successfully!")


    return products, sales

