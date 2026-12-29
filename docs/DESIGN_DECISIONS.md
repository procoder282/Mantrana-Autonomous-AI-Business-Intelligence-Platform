# Design decisions

| Decision | Reason | Trade-off |
|---|---|---|
| Parquet files | Much faster to reload than Excel | Extra conversion step |
| Drop exact duplicates | Sheets appear to overlap in early December 2010 | A genuine repeated line could be lost |
| Keep returns separately | Gives correct net revenue | Two tables to combine |
| Keep stock codes starting with 5 digits | Removes postage, fees and manual entries | Also drops a few items such as gift vouchers |
| Keep rows without customer ID | They are real sales | Excluded from segmentation |
| Group products by `StockCode` | Descriptions vary | A name lookup is needed for display |
| K = 4 segments | Actionable groups | Lower silhouette than K = 2 |
| Calculations in code | Accurate and repeatable | Each analysis needs a function |