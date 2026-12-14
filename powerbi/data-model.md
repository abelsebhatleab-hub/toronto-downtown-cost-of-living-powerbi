# Data model

Star schema built for Power BI. Cleaned tables live in
[`../data/clean/`](../data/clean/) and are regenerated from the sourced
raw CSVs by [`../src/build_dataset.py`](../src/build_dataset.py).

![Star schema diagram](../visuals/data_model_diagram.png)

## Tables

| Table | Grain | Rows | Purpose |
|---|---|---:|---|
| `fact_cost_observation` | One sourced cost figure | 43 | Every rent / grocery / utility / transit / eating-out figure, with basis and notes |
| `fact_scenario_cost` | One budget line in one scenario | 28 | Modelled monthly budgets (sourced prices + labelled assumptions) |
| `fact_grocery_price` | One item in one month | 30 | 15-staple grocery basket, Jan 2025 vs Jan 2026 (StatCan national medians) |
| `dim_area` | One area | 18 | Downtown neighbourhoods, downtown zone, city, CMA, Canada; `is_downtown` flag |
| `dim_category` | One item | 22 | Category → subcategory → item hierarchy |
| `dim_month` | One month | 11 | Period dimension (`month_key` = YYYYMM) |
| `dim_source` | One source | 13 | Source name, type, geography scope, URL, accessed date |
| `dim_scenario` | One scenario | 5 | Budget scenario names and notes |

## Relationships (all single-direction, dimension → fact)

| From (one) | To (many) | Key |
|---|---|---|
| `dim_area` | `fact_cost_observation` | `area_key` |
| `dim_category` | `fact_cost_observation` | `category_key` |
| `dim_month` | `fact_cost_observation` | `month_key` |
| `dim_source` | `fact_cost_observation` | `source_key` |
| `dim_scenario` | `fact_scenario_cost` | `scenario_key` |

Notes:

- `fact_scenario_cost.category` is a grouping label kept on the fact
  table (Housing / Food / Utilities / Transport). `dim_category` is
  item-grained, so it is deliberately **not** related to the scenario
  fact — a `category_key` there would point at an arbitrary item row.
- `fact_grocery_price` is a small standalone fact (item + month_key);
  relate `month_key` to `dim_month` if you want the month slicer to
  drive it, otherwise use its own `period_label`.
- `monthly_cost_cad` is blank where a source published only a range;
  `cost_low_cad` / `cost_high_cad` hold the range and
  `cost_midpoint_cad` holds the midpoint (or the single figure where
  one exists). Use the midpoint for charting ranges, and say so.
- Mark `dim_month` as the date table (Table tools → Mark as date
  table → `month_start`) if you add time-intelligence measures.
- Hide all `*_key` columns in report view; keep `basis` and `notes`
  visible for tooltips and the sources page.
