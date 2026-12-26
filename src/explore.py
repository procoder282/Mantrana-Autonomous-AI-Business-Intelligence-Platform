import pandas as pd

sheets = pd.read_excel("data/raw/online_retail_II.xlsx", sheet_name=None)  # both years
df = pd.concat(sheets.values(), ignore_index=True)
for col in ["Invoice", "StockCode", "Description"]:
    df[col] = df[col].astype("string")   # mixed types break parquet
df.to_parquet("data/processed/raw.parquet")

df.info()
print(df.describe())
print("Missing:\n", df.isna().sum())
print("Duplicates:", df.duplicated().sum())
print("Cancellations:", df["Invoice"].str.startswith("C").sum())
print("Dates:", df["InvoiceDate"].min(), "to", df["InvoiceDate"].max())