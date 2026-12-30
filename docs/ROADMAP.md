# Mantrana roadmap

Target: a working first version in about 5-6 days.

## Version 1

| Day | Work | Done when | Status |
|---|---|---|---|
| 1 | Setup, data cleaning, KPIs | Net revenue and core KPIs run from code | Done |
| 2 | Dashboard, RFM segmentation | Charts and named segments in Streamlit | Done |
| 3 | XGBoost sales forecasting | Compared with a naive baseline on unseen weeks | Done |
| 4 | LangGraph agents (linear flow) | A question returns an answer built from tool results | Planned |
| 5 | Investigation, validation loop, PDF export | Unsupported claims are sent back; ReportLab report downloads | Planned |
| 6 | Testing, benchmark, deployment, docs | Linear vs feedback-loop results recorded; app is live | Planned |

## Later
- CSV upload with column mapping
- Anomaly detection
- Docker and CI

## Risks
| Risk | Response |
|---|---|
| About two years of data limits forecasting | Report the baseline comparison honestly |
| Free LLM API rate limits | Cache responses and keep the benchmark small |
| Dataset is not committed to Git | Decide how the deployed app gets its data before Day 6 |
| Schedule slips | Cut deployment extras before accuracy and validation |