# Dashboard build guide

Build the report in **Power BI Desktop** (free) from the tables in
`data/clean/`. Budget about 60–90 minutes the first time.

## 0. Setup

1. Load the eight CSVs and create relationships — see
   [`power-query.md`](power-query.md) and [`data-model.md`](data-model.md).
2. **View → Themes → Browse for themes** → pick
   [`theme.json`](theme.json) (navy/teal/coral/amber palette).
3. Create a measures table (`_Measures`) and add every measure from
   [`measures.dax`](measures.dax). Format currency as `$#,##0`,
   shares/premiums as percentages with one decimal.
4. Page size 16:9 for every page. Add a navy title band
   (Insert → Shapes → Rectangle, fill `#12263A`) with white bold
   Segoe UI text on each page.

## Page 1 — Downtown at a glance

Question it answers: *What does downtown cost, in one screen?*

- **4 KPI cards** (top row): `Downtown 1BR Asking Rent (Oct 2026)`,
  `Downtown Asking Premium %`, `Neighbourhood Rent Spread $`,
  cheapest scenario total (`Cheapest Scenario Total`).
- **Clustered bar chart**: average 1-bedroom rent by downtown
  neighbourhood — Axis `dim_area[area]`, Value `Observed Monthly Cost`;
  visual filters: `area_type = Downtown neighbourhood`,
  `item = 1 bedroom`, `month_key = 202610`. Sort descending.
  Conditional formatting: data bars or colour scale teal → coral.
- **Stacked bar chart**: scenario totals by category — Axis
  `dim_scenario[scenario_name]`, Legend
  `fact_scenario_cost[category]`, Value `Scenario Monthly Total`.
- **Slicers**: `dim_area[is_downtown]`, `dim_category[category]`.
- **Text box** with the headline finding (premium + spread), citing
  liv.rent Oct 2026 and CMHC Oct 2026.

## Page 2 — Rent by neighbourhood

Question it answers: *Where downtown is cheaper or pricier, and how
do asking rents compare with sitting-tenant rents?*

- **Bar chart** (as Page 1) with data labels on, plus a **table**
  beside it: neighbourhood, 1BR rent, `basis`, source name
  (`dim_source[source_name]`).
- **Column chart**: Toronto Central 1BR sitting rent over time —
  Axis `dim_month[year_month_label]`, Value `Observed Monthly Cost`;
  filters: `area = Toronto Central`, `item = 1 bedroom`,
  source = CMHC Toronto Central. Shows Oct 2024 → 2025 → 2026.
- **Cards**: `Downtown Sitting Premium $` and `%` (CMHC Oct 2025,
  Toronto Central vs Toronto CMA).
- **Slicers**: `dim_category[item]` (Studio / 1 bedroom / 2 bedroom /
  shared room), `dim_source[source_name]`.
- **Footnote text box**: asking rent ≠ sitting-tenant rent; shared
  rooms are ranges — midpoint is charted and labelled.

## Page 3 — Monthly budget scenarios

Question it answers: *What would my month actually cost?*

- **Stacked bar chart** (as Page 1) with total labels.
- **Matrix**: rows `dim_scenario[scenario_name]`, columns
  `fact_scenario_cost[category]`, values `Scenario Monthly Total`;
  conditional formatting data bars on the total column.
- **Cards**: `Rent Share %` (with a scenario slicer), `Scenario
  Annual Total`, `Vs Cheapest Scenario $`.
- **What-if**: add the *Meals Out per Month* parameter slicer
  (see `measures.dax`) and a card showing
  `Scenario Total With What-If Eating Out`.
- **Slicer**: `dim_scenario[scenario_name]` (single-select for the
  cards; keep the bar chart unfiltered via Edit interactions).
- **Footnote**: eating out = 4 × $25 assumption; utilities/internet/
  groceries are Toronto-/Canada-wide figures, only rent is
  downtown-specific; shared-room scenario excludes utilities/internet.

## Page 4 — Groceries & eating out

Question it answers: *What does food cost, and how fast is it rising?*

- **Clustered column chart**: grocery basket by item, Jan 2025 vs
  Jan 2026 — Axis `fact_grocery_price[item]`, Legend
  `period_label`, Value `Grocery Basket Total`. Sort by Jan 2026 desc.
- **Cards**: `Grocery Basket Jan 2026`, `Grocery Basket Change %`.
- **Bar chart**: eating-out prices — Axis `dim_category[item]`,
  Value `Observed Monthly Cost`; filter `subcategory = Eating out`.
- **Table**: grocery spending estimates with source and geography
  scope, so Canada-wide vs Toronto-wide is explicit.
- **Footnote**: basket prices are Statistics Canada **national**
  medians — Toronto shelf prices are not published in that table.

## Page 5 — Sources & methods

Question it answers: *Can I trust these numbers?*

- **Table**: `dim_source` — source name, type, geography scope,
  accessed date, URL (set URL column data category to Web URL).
- **Text boxes**: how scenarios were modelled, what is
  downtown-specific vs Toronto-/Canada-wide, range midpoints,
  asking vs sitting rents, and the link to `SOURCES.md` in the repo.
- **Model screenshot**: paste a screenshot of Model view here.

## Finish

1. Check every visual against `outputs/key_findings.md` — the numbers
   must match.
2. Save as `toronto-downtown-cost-of-living.pbix` (keep it out of git
   or add it deliberately — it is a binary file).
3. Export page screenshots into [`../screenshots/`](../screenshots/)
   and update that README's status table.
4. Optional: publish to the Power BI service and add the link to the
   main README.
