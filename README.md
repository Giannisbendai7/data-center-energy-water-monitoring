# Data Center Energy & Water Monitoring Platform

An end-to-end data analytics and engineering project for monitoring data center energy consumption, water usage, operational efficiency, and estimated carbon emissions.

## Project Overview

Data centers consume significant amounts of electricity and water. Monitoring these resources helps identify operational inefficiencies and understand their environmental impact.

This project implements a data pipeline that ingests operational metrics from CSV files, validates and stores the data in MySQL, calculates sustainability indicators, and presents analytical insights through an interactive Streamlit dashboard.

**Note:** The current dataset contains simulated operational measurements. It does not represent real data center telemetry.

## Key Features

- CSV data ingestion using Python and Pandas.
- Data validation and quality checks.
- ETL pipeline (Extract, Transform, Load).
- MySQL database integration.
- Duplicate timestamp detection to avoid repeated ingestion.
- SQL-based analytical queries.
- Power Usage Effectiveness (PUE) calculation.
- Water Usage Effectiveness (WUE) calculation.
- Estimated CO₂ emissions.
- Interactive Streamlit dashboard.
- Automated tests using Pytest.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analytics |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| MySQL | Relational database |
| SQLAlchemy | Database connectivity |
| PyMySQL | MySQL driver |
| Streamlit | Interactive dashboard |
| Matplotlib & Seaborn | Data visualization |
| Scikit-learn | Machine learning libraries |
| Pytest | Automated testing |
| Git & GitHub | Version control |

## Architecture

The project follows a simple end-to-end data engineering workflow:

1. **Extract:** Read operational metrics from CSV files.
2. **Transform:** Convert timestamps, prepare columns, and validate data.
3. **Load:** Store validated records in MySQL.
4. **Analyze:** Calculate energy efficiency, water efficiency, and estimated emissions.
5. **Visualize:** Display KPIs and trends through Streamlit.

## Key Metrics

### Power Usage Effectiveness (PUE)

Measures total facility energy relative to IT equipment energy.

`PUE = Total Facility Energy / IT Energy`

### Water Usage Effectiveness (WUE)

Measures water consumption relative to IT energy consumption.

`WUE = Water Consumption (Liters) / IT Energy (kWh)`

### Estimated CO₂ Emissions

`CO₂ = Total Facility Energy (kWh) × Emission Factor`

The current illustrative emission factor is 0.4 kg CO₂/kWh. It is not a verified electricity-grid emission factor.

## Project Structure

```text
data-center-energy-water-monitoring/
├── data/
│   ├── raw/
│   └── processed/
├── src/
│   ├── ingestion/
│   │   ├── data_loader.py
│   │   └── db_connection.py
│   ├── processing/
│   │   ├── data_quality.py
│   │   └── etl_pipeline.py
│   └── analytics/
│       ├── analysis.py
│       ├── emissions.py
│       └── metrics.py
├── sql/
│   └── analytics_queries.sql
├── notebooks/
├── dashboard/
│   └── app.py
├── tests/
│   └── test_metrics.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/Giannisbendai7/data-center-energy-water-monitoring.git
cd data-center-energy-water-monitoring
```

### 2. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure database credentials

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=data_center_monitoring
DB_USER=root
DB_PASSWORD=your_mysql_password
```

Make sure MySQL is running and the database and required table have been created.

### 5. Run the ETL pipeline

```bash
python -m src.processing.etl_pipeline
```

### 6. Run the analytics module

```bash
python -m src.analytics.analysis
```

### 7. Launch the dashboard

```bash
PYTHONPATH=. streamlit run dashboard/app.py
```

### 8. Run automated tests

```bash
python -m pytest -v
```

## Testing

The initial automated test suite validates:

- PUE calculations.
- WUE calculations.
- CO₂ emissions estimation.

Current test status: 3 tests passing.

## Current Project Status

Implemented:
- Project structure and Python modules.
- CSV ingestion and data validation.
- MySQL database integration.
- ETL pipeline with duplicate timestamp checks.
- SQL analytical queries.
- Energy, water, and emissions calculations.
- Interactive Streamlit dashboard.
- Initial automated test suite.

Planned improvements:
- Expand automated test coverage.
- Add more advanced SQL analytics.
- Introduce time-series forecasting.
- Improve dashboard filtering and visualization.
- Explore real-world public data sources.

## Data Limitations

All current operational measurements are simulated for development and demonstration purposes.

The CO₂ emission factor is illustrative. Results should not be interpreted as verified environmental measurements.

## Author

John (Giannis) Bendaj

GitHub: https://github.com/Giannisbendai7