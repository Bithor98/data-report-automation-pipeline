import pandas as pd


def generate_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate a sales summary by product.
    """
    summary = (
        df.groupby("product", as_index=False)
        .agg(
            avg_price=("price", "mean"),
            total_quantity=("quantity", "sum")
        )
    )

    summary["revenue"] = summary["avg_price"] * summary["total_quantity"]

    return summary.sort_values(by="revenue", ascending=False)