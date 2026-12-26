import pandas as pd

df = pd.read_parquet("data/processed/raw.parquet").drop_duplicates()
print("After dedup:", len(df))

is_product = df["StockCode"].str.match(r"\d{5}")
print("Removed codes:\n", df.loc[~is_product, "StockCode"].value_counts().head(20))

df = df[is_product & (df["Price"] > 0)].copy()
df["Revenue"] = df["Quantity"] * df["Price"]

cancelled = df["Invoice"].str.startswith("C")
sales = df[~cancelled & (df["Quantity"] > 0)]
returns = df[cancelled]

sales.to_parquet("data/processed/sales.parquet")
returns.to_parquet("data/processed/returns.parquet")

gross, refunded = sales["Revenue"].sum(), -returns["Revenue"].sum()
print(f"Sales rows: {len(sales)}, return rows: {len(returns)}")
print(f"Gross: {gross:,.0f}  Returns: {refunded:,.0f}  Net: {gross - refunded:,.0f}")