
import pandas as pd

# Load datasets
products = pd.read_csv("data/raw/products.csv")
sales = pd.read_csv("data/raw/historical_sales.csv")

# Display first five records
print("\nPRODUCT DATA")
print(products.head())

print("\nSALES DATA")
print(sales.head())

# Display dataset information
print("\nPRODUCT INFORMATION")
products.info()

print("\nSALES INFORMATION")
sales.info()

# Display statistical summary
print("\nSALES STATISTICS")
print(sales.describe())
