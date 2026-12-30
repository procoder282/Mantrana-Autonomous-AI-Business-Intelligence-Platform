import pandas as pd
from xgboost import XGBRegressor
from src.kpis import load

sales, returns = load()
df = pd.concat([sales, returns])
y = df.set_index("InvoiceDate")["Revenue"].resample("W").sum().iloc[:-1]  # drop partial week

X = pd.DataFrame(index=y.index)
for lag in [1, 2, 4, 52]:
    X[f"lag_{lag}"] = y.shift(lag)
X["rolling_4"] = y.shift(1).rolling(4).mean()  # past weeks only
X["week"] = X.index.isocalendar().week.astype(int)

X, target = X.iloc[4:], y.iloc[4:]
train, test = slice(None, -12), slice(-12, None)

model = XGBRegressor(n_estimators=200, max_depth=3, learning_rate=0.05, random_state=42)
model.fit(X.iloc[train], target.iloc[train])

preds = pd.DataFrame({
    "actual": target.iloc[test],
    "xgboost": model.predict(X.iloc[test]),
    "naive": X["lag_1"].iloc[test],
    "seasonal_naive": X["lag_52"].iloc[test]})

for name in ["xgboost", "naive", "seasonal_naive"]:
    error = (preds["actual"] - preds[name]).abs()
    print(f"{name}: MAE {error.mean():,.0f}  WAPE {error.sum() / preds['actual'].sum():.1%}")

preds.to_parquet("data/processed/forecast.parquet")