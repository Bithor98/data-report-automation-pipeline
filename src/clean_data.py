import pandas as pd


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean the input dataset:
    - remove duplicates
    - remove missing values
    - normalize column names
    """
    df = df.copy()

    df = df.drop_duplicates()
    df = df.dropna()

    df.columns = [col.strip().lower() for col in df.columns]

    return df