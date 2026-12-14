# Power Query transformation steps

The cleaned CSVs in `data/clean/` are already typed and keyed, so
loading them is mostly "promote headers + set types". The steps below
document exactly what to do in Power BI Desktop, plus the M code for
the fact table so the load is reproducible.

## Load the tables

1. **Home → Get data → Text/CSV**, load each file in `data/clean/`:
   `dim_area`, `dim_category`, `dim_month`, `dim_source`,
   `dim_scenario`, `fact_cost_observation`, `fact_scenario_cost`,
   `fact_grocery_price`.
2. For each query, confirm **Use first row as headers** is applied
   (Power BI usually does this automatically for CSV).
3. Set column types (Transform → Data type):
   - All `*_key` columns → **Whole Number**
   - `monthly_cost_cad`, `cost_low_cad`, `cost_high_cad`,
     `cost_midpoint_cad`, `price_cad` → **Decimal Number**
   - `dim_month[month_start]` → **Date**
   - `dim_source[accessed_date]` → **Date**
   - Everything else → **Text**
4. **Close & Apply**, then create the relationships listed in
   [`data-model.md`](data-model.md) (Model view → drag key to key).
5. Hide the `*_key` columns in report view.

## M code (fact_cost_observation example)

Home → Transform data → select the query → Advanced Editor. Replace
the file path with your local clone path. The same pattern applies to
every table — only the path, column names, and types change.

```powerquery
let
    Source = Csv.Document(
        File.Contents("C:\path\to\repo\data\clean\fact_cost_observation.csv"),
        [Delimiter = ",", Columns = 12, Encoding = 65001, QuoteStyle = QuoteStyle.Csv]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"observation_key", Int64.Type},
        {"area_key", Int64.Type},
        {"category_key", Int64.Type},
        {"month_key", Int64.Type},
        {"source_key", Int64.Type},
        {"period_label", type text},
        {"monthly_cost_cad", type number},
        {"cost_low_cad", type number},
        {"cost_high_cad", type number},
        {"cost_midpoint_cad", type number},
        {"basis", type text},
        {"notes", type text}
    }),
    TrimmedText = Table.TransformColumns(ChangedTypes, {
        {"period_label", Text.Trim, type text},
        {"basis", Text.Trim, type text},
        {"notes", Text.Trim, type text}
    })
in
    TrimmedText
```

## Transformations already applied upstream (Python)

So the Power Query layer stays thin, `src/build_dataset.py` already:

- standardised area/category/item names across sources,
- assigned surrogate keys (`area_key`, `category_key`, …),
- parsed reference periods into `month_key` (YYYYMM),
- computed `cost_midpoint_cad` where a source published only a range,
- attached source metadata (type, geography scope, URL) in
  `dim_source`,
- built the five scenario budgets from sourced prices plus labelled
  assumptions (each line's `basis` says which).
