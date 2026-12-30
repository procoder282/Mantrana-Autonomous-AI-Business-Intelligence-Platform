import plotly.express as px
import streamlit as st
from src.kpis import load, summary, monthly_revenue, top_by
import pandas as pd

st.set_page_config(page_title="Mantrana", layout="wide")
st.title("Mantrana: AI Business Intelligence")

sales, returns = st.cache_data(load)()

kpis = summary(sales, returns)
labels = ["Net revenue (£)", "Orders", "Customers", "Avg order value (£)"]
for col, label, value in zip(st.columns(4), labels, kpis.values()):
    col.metric(label, f"{value:,.0f}")

monthly = monthly_revenue(sales, returns)
st.plotly_chart(px.line(x=monthly.index.astype(str), y=monthly.values,
                        title="Monthly net revenue",
                        labels={"x": "Month", "y": "£"}))

left, right = st.columns(2)

names = sales.groupby("StockCode")["Description"].first()
products = top_by(sales, returns, "StockCode")
left.plotly_chart(px.bar(x=products.values, y=names.reindex(products.index),
                         orientation="h", title="Top 10 products",
                         labels={"x": "£", "y": ""}))

countries = top_by(sales, returns, "Country", 5)
right.plotly_chart(px.bar(x=countries.index, y=countries.values,
                          title="Top 5 countries",
                          labels={"x": "", "y": "£"}))

rfm = pd.read_parquet("data/processed/segments.parquet")
table = rfm.groupby("segment").agg(
    customers=("monetary", "size"), recency=("recency", "mean"),
    orders=("frequency", "mean"), revenue=("monetary", "sum"))
st.subheader("Customer segments")
st.dataframe(table.round(1))
st.plotly_chart(px.bar(table, y="revenue", title="Revenue by segment"))

forecast = pd.read_parquet("data/processed/forecast.parquet")
st.subheader("Sales forecast: last 12 weeks (test)")
st.plotly_chart(px.line(forecast, labels={"value": "£", "InvoiceDate": "Week"}))
st.caption("Seasonal naive performs best (WAPE 14.8%).")