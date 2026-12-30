import pandas as pd
from langchain_core.tools import tool
from src.kpis import load, summary, monthly_revenue, top_by

sales, returns = load()

@tool
def get_kpis() -> dict:
    """Overall net revenue, orders, customers and average order value."""
    return summary(sales, returns)

@tool
def get_monthly_revenue() -> dict:
    """Net revenue for each complete month."""
    return {str(k): round(float(v)) for k, v in monthly_revenue(sales, returns).items()}

@tool
def get_top_products() -> list:
    """Top 10 products by net revenue, all time."""
    names = sales.groupby("StockCode")["Description"].first()
    return [{"product": str(names.get(c, c)), "revenue": round(float(v))}
            for c, v in top_by(sales, returns, "StockCode").items()]

@tool
def get_segments() -> dict:
    """Customer count and revenue for each RFM segment."""
    rfm = pd.read_parquet("data/processed/segments.parquet")
    table = rfm.groupby("segment")["monetary"].agg(customers="size", revenue="sum")
    return table.round().to_dict("index")

@tool
def forecast_next_week() -> dict:
    """Forecast of net revenue for the week after the data ends."""
    df = pd.concat([sales, returns])
    y = df.set_index("InvoiceDate")["Revenue"].resample("W").sum().iloc[:-1]
    return {"week_ending": str((y.index[-1] + pd.Timedelta(weeks=1)).date()),
            "forecast": round(float(y.iloc[-52])),
            "method": "seasonal naive", "test_wape": "14.8%"}

TOOLS = [get_kpis, get_monthly_revenue, get_top_products, get_segments, forecast_next_week]