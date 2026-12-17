from pathlib import Path
import pandas as pd
from sqlalchemy import text

from src.ingestion.db_connection import engine


def run_etl():
    # 1. EXTRACT
    file_path = Path("data/raw/data_center_metrics.csv")
    df = pd.read_csv(file_path)

    # 2. TRANSFORM
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df = df.rename(columns={"timestamp": "recorded_at"})
    df["source"] = "simulated"

    # 3. VALIDATE
    required_columns = [
        "recorded_at",
        "it_energy_kwh",
        "total_facility_energy_kwh",
        "water_consumption_liters",
        "source"
    ]

    if df[required_columns].isnull().any().any():
        raise ValueError("Dataset contains missing values.")

    if (df["it_energy_kwh"] <= 0).any():
        raise ValueError("IT energy must be positive.")

    if (df["total_facility_energy_kwh"] < df["it_energy_kwh"]).any():
        raise ValueError("Facility energy cannot be lower than IT energy.")

    if df["recorded_at"].duplicated().any():
        raise ValueError("Duplicate timestamps detected in CSV.")

    # 4. LOAD: Find existing timestamps in MySQL
    query = text("SELECT recorded_at FROM energy_water_metrics")

    with engine.connect() as connection:
        existing = pd.read_sql(query, connection)

    existing_timestamps = set(
        pd.to_datetime(existing["recorded_at"])
    )

    df = df[
        ~df["recorded_at"].isin(existing_timestamps)
    ]

    if df.empty:
        print("ETL completed: No new records to insert.")
        return

    # 5. INSERT only new records
    df.to_sql(
        name="energy_water_metrics",
        con=engine,
        if_exists="append",
        index=False
    )

    print(f"ETL completed successfully: {len(df)} new rows inserted.")


if __name__ == "__main__":
    run_etl()
