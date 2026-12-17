import pandas as pd
from sqlalchemy import text

from src.ingestion.db_connection import engine


def load_metrics() -> pd.DataFrame:
    query = text("""
        SELECT
            recorded_at,
            it_energy_kwh,
            total_facility_energy_kwh,
            water_consumption_liters
        FROM energy_water_metrics
        ORDER BY recorded_at
    """)

    with engine.connect() as connection:
        df = pd.read_sql(query, connection)

    return df


def analyze_metrics(df: pd.DataFrame) -> pd.DataFrame:
    df["pue"] = (
        df["total_facility_energy_kwh"] /
        df["it_energy_kwh"]
    )

    df["wue"] = (
        df["water_consumption_liters"] /
        df["it_energy_kwh"]
    )

    df["estimated_co2_kg"] = (
        df["total_facility_energy_kwh"] * 0.4
    )

    numeric_columns = df.select_dtypes(include="number").columns
    df[numeric_columns] = df[numeric_columns].round(3)

    return df


if __name__ == "__main__":
    data = load_metrics()
    results = analyze_metrics(data)

    print("\nDATA CENTER ENERGY & WATER ANALYSIS")
    print(results.to_string(index=False))