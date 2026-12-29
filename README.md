# Mantrana: Autonomous AI Business Intelligence Platform

Turns raw retail transactions into KPIs, customer segments and, in later phases, forecasts and agent-driven investigations.

## Status
| Feature | State |
|---|---|
| Data cleaning, KPIs, dashboard | Done |
| RFM customer segmentation | Done |
| XGBoost sales forecasting | Planned |
| LangGraph agents and validation | Planned |
| ReportLab PDF reports | Planned |
| CSV upload, anomaly detection | Later |

## Setup (Windows)
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt

Download [Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii) and place `online_retail_II.xlsx` in `data/raw/`. Create `data/processed/` if it does not exist.

## Run (in this order)
    python src/explore.py
    python src/clean.py
    python -m src.segment
    streamlit run app.py

## Documentation
- [Architecture](docs/ARCHITECTURE.md)
- [Design decisions](docs/DESIGN_DECISIONS.md)
- [Experiments](docs/EXPERIMENTS.md)
- [Roadmap](docs/ROADMAP.md)

## Limitations
- No cost data, so revenue is analysed, not profit.
- December 2011 is partial and is left out of the monthly trend.
- Segmentation covers only transactions with a customer ID.