from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd


def generate_revenue_chart(summary_df: pd.DataFrame, output_dir: Path) -> Path:
    """
    Generate a bar chart with revenue by product.
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    chart_path = output_dir / "revenue_by_product.png"

    plt.figure(figsize=(8, 5))
    plt.bar(summary_df["product"], summary_df["revenue"])
    plt.title("Revenue by Product")
    plt.xlabel("Product")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(chart_path)
    plt.close()

    return chart_path