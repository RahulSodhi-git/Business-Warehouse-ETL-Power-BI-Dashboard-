<p align="center"><img src="assets/animated-pipeline.svg" alt="Animated business warehouse ETL pipeline" width="100%"></p>

# Business Warehouse ETL & Power BI Dashboard

<p align="center"><strong>From raw transactions to decision-ready Power BI insights.</strong></p>

<p align="center"><img alt="Python" src="https://img.shields.io/badge/Python-ETL-3776AB?logo=python&logoColor=white"> <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-warehouse-4169E1?logo=postgresql&logoColor=white"> <img alt="Power BI" src="https://img.shields.io/badge/Power%20BI-dashboard-F2C811?logo=powerbi&logoColor=black"></p>

An end-to-end **data-warehouse ETL pipeline** for a beverage-sales business case:
raw transactional CSVs are **cleaned and reshaped in Python**, loaded into a
**PostgreSQL** warehouse, and served to a **Power BI dashboard** for business
analysis (customer segmentation, churn, supplier performance, revenue efficiency).

---

## Pipeline

```
Raw CSVs  ──►  Clean & transform (pandas)  ──►  PostgreSQL warehouse  ──►  Power BI
(given data)      cleaning data.py               upload the data.py        dashboard
```

1. **Extract** — three raw source files (`customer`, `material`, `order` details),
   semicolon-delimited exports.
2. **Transform** — `cleaning data.py` standardises column names, fixes ID/date types,
   drops empty columns, and derives dozens of analysis-ready tables (customer
   categories, monthly quantity/revenue, churn, supplier market share, etc.).
3. **Load** — `upload the data.py` writes the cleaned tables into PostgreSQL via
   SQLAlchemy.
4. **Visualise** — a Power BI report on top of the warehouse (see the included
   project PDF for the dashboard walkthrough).

---

## Repository layout

```
Business_dashboard_project.pdf          # dashboard walkthrough / report
Data Engineering/
├── given data/                         # raw source CSVs (extract)
└── Cleaning and processing of data/
    ├── Cleaning the data/
    │   ├── cleaning data.py            # transform step
    │   └── upload the data.py          # load step (→ PostgreSQL)
    └── Data Engineered/                # derived analysis-ready tables
```

---

## Getting started

```bash
pip install pandas sqlalchemy psycopg2-binary openpyxl
```

Set your database connection as environment variables (the load script reads them):

```bash
export PGUSER=postgres
export PGPASSWORD=your_password
export PGHOST=localhost
export PGPORT=5432
export PGDATABASE=business_dashboard_db
```

Then run the pipeline:

```bash
python "Data Engineering/Cleaning and processing of data/Cleaning the data/cleaning data.py"
python "Data Engineering/Cleaning and processing of data/Cleaning the data/upload the data.py"
```

Open the Power BI report and point it at the PostgreSQL database.

---

## Tech stack

**Python** (pandas, SQLAlchemy) · **PostgreSQL** · **Power BI**
