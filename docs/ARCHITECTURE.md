# Architecture

## Current
```mermaid
flowchart LR
  A[Excel dataset] --> B[explore.py]
  B --> C[raw.parquet]
  C --> D[clean.py]
  D --> E[sales and returns parquet]
  E --> F[kpis.py]
  E --> G[segment.py]
  G --> H[segments.parquet]
  F --> I[Streamlit app.py]
  H --> I
```

| Module | Responsibility |
|---|---|
| `src/explore.py` | Load both sheets, profile, save as Parquet |
| `src/clean.py` | Deduplicate, filter, separate sales and returns |
| `src/kpis.py` | Reusable KPI functions |
| `src/segment.py` | RFM features, K-Means, baseline |
| `app.py` | Dashboard |

## Planned
```mermaid
flowchart LR
  Q[Question] --> A[Data Analyst]
  A --> P[ML Prediction]
  P --> I[Investigation]
  I --> V{Validation}
  V -- rejected --> I
  V -- approved --> R[Reporting and PDF]
```
Agents will call Python functions as tools. The LLM plans and explains; code calculates.