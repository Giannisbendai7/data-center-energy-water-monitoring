"""
Data ingestion module.

Responsible for loading raw energy and water monitoring data.
"""

from pathlib import Path

import pandas as pd


def load_csv(file_path: str | Path) -> pd.DataFrame:
    """
    Load a CSV file into a pandas DataFrame.

    Args:
        file_path: Path to the CSV file.

    Returns:
        Loaded pandas DataFrame.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file is empty.
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    if path.suffix.lower() != ".csv":
        raise ValueError("The input file must be a CSV file.")

    df = pd.read_csv(path)

    if df.empty:
        raise ValueError(f"The CSV file is empty: {path}")

    return df
