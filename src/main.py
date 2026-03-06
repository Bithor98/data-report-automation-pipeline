from pathlib import Path
import logging
import pandas as pd

from clean_data import clean_dataset
from generate_report import generate_summary
from plot_report import generate_revenue_chart


def setup_logger() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s"
    )


def main():
    setup_logger()

    project_root = Path(__file__).resolve().parents[1]
    input_file = project_root / "data" / "sales_data.csv"
    output_dir = project_root / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    logging.info("Reading input dataset")
    df = pd.read_csv(input_file)

    logging.info("Cleaning dataset")
    df_clean = clean_dataset(df)
    cleaned_path = output_dir / "cleaned_data.csv"
    df_clean.to_csv(cleaned_path, index=False)

    logging.info("Generating sales summary")
    report = generate_summary(df_clean)
    report_path = output_dir / "sales_report.csv"
    report.to_csv(report_path, index=False)

    logging.info("Generating revenue chart")
    chart_path = generate_revenue_chart(report, output_dir)

    logging.info(f"Cleaned dataset saved to: {cleaned_path}")
    logging.info(f"Sales report saved to: {report_path}")
    logging.info(f"Chart saved to: {chart_path}")
    logging.info("Pipeline executed successfully")


if __name__ == "__main__":
    main()