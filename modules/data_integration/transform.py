
import pandas as pd


def merge_sales_with_products(products, sales):
    """Combine sales records with product information."""

    combined_data = pd.merge(
        sales,
        products,
        on="product_id",
        how="left",
        validate="many_to_one"
    )

    return combined_data
