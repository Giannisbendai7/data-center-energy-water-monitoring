import pandas as pd


def calculate_pue(df: pd.DataFrame) -> pd.Series:
    """
    Calculate Power Usage Effectiveness (PUE).
    """
    return df["total_facility_energy_kwh"] / df["it_energy_kwh"]


def calculate_wue(df: pd.DataFrame) -> pd.Series:
    """
    Calculate Water Usage Effectiveness (WUE).
    """
    return df["water_consumption_liters"] / df["it_energy_kwh"]