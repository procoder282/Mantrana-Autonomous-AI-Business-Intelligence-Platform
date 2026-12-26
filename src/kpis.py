import pandas as pd

def load():
    sales = pd.read_parquet("data/processed/sales.parquet")
    returns = pd.read_parquet("data/processed/returns.parquet")
    return sales, returns

def summary(sales, returns):
    net = sales["Revenue"].sum() + returns["Revenue"].sum()
    return {
        "net_revenue": round(float(net), 2),
        "orders": sales["Invoice"].nunique(),
        "customers": sales["Customer ID"].nunique(),
        "avg_order_value": round(float(sales["Revenue"].sum() / sales["Invoice"].nunique()), 2),
    }

def monthly_revenue(sales, returns):
    df = pd.concat([sales, returns])
    monthly = df.groupby(df["InvoiceDate"].dt.to_period("M"))["Revenue"].sum()
    return monthly[monthly.index < pd.Period("2011-12", "M")]  # drop partial month

def top_by(sales, returns, column, n=10):
    df = pd.concat([sales, returns])
    return df.groupby(column)["Revenue"].sum().nlargest(n)

if __name__ == "__main__":
    s, r = load()
    print(summary(s, r))
    print(monthly_revenue(s, r))
    print(top_by(s, r, "StockCode"))
    print(top_by(s, r, "Country", 5))