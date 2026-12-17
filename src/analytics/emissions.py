import pandas as pd


def calculate_co2_emissions(
    df: pd.DataFrame,
    emission_factor: float = 0.4
) -> pd.Series:
    """
    Estimate CO2 emissions in kg.

    emission_factor: kg CO2 per kWh of electricity.
    Default value is illustrative, not a real grid factor.
    """

    return df["total_facility_energy_kwh"] * emission_factor