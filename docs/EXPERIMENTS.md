# Experiments

## 1. Data cleaning
| Measure | Value |
|---|---|
| Raw rows | 1,067,371 |
| Duplicates removed | 34,335 |
| Sales rows | 1,003,214 |
| Return rows | 17,914 |
| Gross revenue (£) | 19,642,692 |
| Returns (£) | 716,426 |
| Net revenue (£) | 18,926,266 |

## 2. Customer segmentation
Features: recency, frequency, monetary (log-transformed, standardised). `random_state=42`.

| K | Silhouette |
|---|---|
| 2 | 0.437 |
| 3 | 0.347 |
| 4 | 0.364 |
| 5 | 0.342 |
| 6 | 0.331 |
| 7 | 0.295 |

| Method (4 groups) | Silhouette |
|---|---|
| K-Means | 0.364 |
| Rank-based baseline | 0.245 |

Caveat: silhouette is distance-based, so it favours K-Means.

| Segment | Customers | Recency (days) | Orders | Avg spend (£) |
|---|---|---|---|---|
| Champions | 1,176 | 27.5 | 19.3 | 10,208 |
| At Risk | 1,457 | 225.1 | 5.1 | 1,866 |
| Potential Loyalists | 1,243 | 28.1 | 3.0 | 827 |
| Hibernating | 1,962 | 393.4 | 1.4 | 311 |

## 3. Forecasting

| Model | MAE (£) | WAPE | vs. Seasonal naive | Rank |
| :--- | ---: | ---: | :--- | :---: |
| Seasonal naive | 41,429 | 14.8% | Baseline | 1 |
| XGBoost | 49,294 | 17.7% | +7,865 (+19.0%) | 2 |
| Naive | 62,100 | 22.2% | +20,671 (+49.9%) | 3 |

XGBoost cuts error by about 21% against naive, but seasonal naive still beats it.
Decision: Mantrana uses seasonal naive for forecasts and keeps XGBoost as the challenger to re-evaluate when there's more data.