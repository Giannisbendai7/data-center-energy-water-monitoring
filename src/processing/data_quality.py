import pandas as pd


def check_data_quality(df: pd.DataFrame) -> dict:
    """
    Perform basic data quality checks on a DataFrame.
    """

    report = {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "empty_columns": df.columns[df.isnull().all()].tolist(),
    }

    return report
