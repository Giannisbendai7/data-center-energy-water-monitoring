SELECT
    recorded_at,
    it_energy_kwh,
    total_facility_energy_kwh,
    water_consumption_liters,
    ROUND(total_facility_energy_kwh / it_energy_kwh, 3) AS pue,
    ROUND(water_consumption_liters / it_energy_kwh, 3) AS wue,
    ROUND(total_facility_energy_kwh * 0.4, 2) AS estimated_co2_kg
FROM energy_water_metrics
ORDER BY recorded_at;