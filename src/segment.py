import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
from src.kpis import load

sales, returns = load()
now = sales["InvoiceDate"].max() + pd.Timedelta(days=1)

rfm = sales.groupby("Customer ID").agg(
    recency=("InvoiceDate", lambda d: (now - d.max()).days),
    frequency=("Invoice", "nunique"))
rfm["monetary"] = pd.concat([sales, returns]).groupby("Customer ID")["Revenue"].sum()
rfm = rfm[rfm["monetary"] > 0].copy()

X = StandardScaler().fit_transform(np.log1p(rfm))  # reduce skew, equalise scales

for k in range(2, 8):
    labels = KMeans(k, n_init=10, random_state=42).fit_predict(X)
    print(k, round(silhouette_score(X, labels), 3))

rfm["segment"] = KMeans(4, n_init=10, random_state=42).fit_predict(X)

score = (rfm["recency"].rank(ascending=False) + rfm["frequency"].rank()
         + rfm["monetary"].rank())
baseline = pd.qcut(score, 4, labels=False)

print("K-Means:", round(silhouette_score(X, rfm["segment"]), 3))
print("Baseline:", round(silhouette_score(X, baseline), 3))
print(rfm.groupby("segment").mean().round(1))
print(rfm["segment"].value_counts())
order = rfm.groupby("segment")["monetary"].mean().sort_values(ascending=False).index
names = ["Champions", "At Risk", "Potential Loyalists", "Hibernating"]
rfm["segment"] = rfm["segment"].map(dict(zip(order, names)))
rfm.to_parquet("data/processed/segments.parquet")