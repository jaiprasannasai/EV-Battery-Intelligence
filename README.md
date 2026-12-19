# EV Battery Intelligence & Predictive Maintenance

## Project Overview
An end-to-end batch data engineering and analytics project that processes electric vehicle battery telemetry data and identifies vehicles requiring maintenance attention.

## Technology Stack
- **Python:** Pandas, NumPy
- **SQL:** PostgreSQL
- **Big Data:** PySpark, Databricks
- **Storage:** Delta Lake
- **Visualization:** Power BI
- **Version Control:** GitHub

## Project Architecture
1. Generate synthetic EV battery telemetry using Python.
2. Clean and validate data using Pandas.
3. Analyze battery telemetry using PostgreSQL.
4. Process data through Bronze, Silver and Gold layers using PySpark and Delta Lake.
5. Calculate battery health metrics and maintenance priorities.
6. Visualize insights using Power BI.

## Key Features
- Processed 1,000 synthetic telemetry records.
- Built Bronze, Silver and Gold data layers.
- Analyzed battery temperature and State of Health (SOH).
- Identified temperature alerts using a project-defined threshold of 45°C.
- Classified 10 vehicles by maintenance priority.
- Created a Power BI dashboard.
- Executed a Databricks notebook job successfully.

## Project Results
| Metric | Result |
|---|---:|
| Total records processed | 1,000 |
| Silver records | 1,000 |
| Vehicles analyzed | 10 |
| Temperature alerts | 320 |
| High-priority vehicles | 2 |
| Medium-priority vehicles | 4 |
| Normal-priority vehicles | 4 |

## Repository Structure
- `python/` – Data generation and cleaning scripts
- `sql/` – SQL analysis
- `databricks/` – PySpark notebook
- `powerbi/` – Power BI dashboard
- `screenshots/` – Dashboard screenshot

## Note
This project uses synthetic EV battery telemetry data. Alert thresholds and maintenance classifications are demonstration rules, not certified battery safety recommendations.

## Author
B.Tech Computer Science Engineering | 2025 Graduate
