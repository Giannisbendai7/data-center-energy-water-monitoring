import pandas as pd

from src.analytics.metrics import calculate_pue, calculate_wue
from src.analytics.emissions import calculate_co2_emissions


def test_calculate_pue():
    df = pd.DataFrame({
        "it_energy_kwh": [100],
        "total_facility_energy_kwh": [150]
    })

    result = calculate_pue(df)

    assert result.iloc[0] == 1.5


def test_calculate_wue():
    df = pd.DataFrame({
        "it_energy_kwh": [100],
        "water_consumption_liters": [40]
    })

    result = calculate_wue(df)

    assert result.iloc[0] == 0.4


def test_calculate_co2_emissions():
    df = pd.DataFrame({
        "total_facility_energy_kwh": [200]
    })

    result = calculate_co2_emissions(df)

    assert result.iloc[0] == 80.0
