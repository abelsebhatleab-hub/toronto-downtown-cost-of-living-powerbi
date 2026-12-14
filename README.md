# 🏙️ Cost of Living in Downtown Toronto — Power BI

**What does it actually cost to live downtown — and where downtown is
cheaper?** A Power BI portfolio project built on sourced data:
CMHC neighbourhood rents, asking rents, TTC fares, groceries,
utilities, and eating out, modelled as a star schema with DAX
measures and five monthly budget scenarios.

> **About this repo:** it contains the cleaned data, the star-schema
> data model, DAX measures, Power Query steps, a report theme, and a
> page-by-page dashboard build guide. The report itself is built in
> Power BI Desktop by following the guide; dashboard screenshots go
> in [`screenshots/`](screenshots/) once built. The charts below are
> Python data previews, **not** Power BI screenshots.

**Author:** Abel Sebhatleab — data analyst.
**Power BI training:** Power BI course on Coursera (certificate
completed). <!-- TODO: replace with exact course name and completion date -->
**Companion project:** [Toronto Student Cost of Living](https://github.com/abelsebhatleab-hub/toronto-student-cost-of-living)
(Streamlit) — this project zooms into downtown and rebuilds the
analysis for Power BI.

---

## 🔑 Key findings

All amounts CAD/month. Full citations in [`SOURCES.md`](SOURCES.md);
computed findings in [`outputs/key_findings.md`](outputs/key_findings.md).

- **Downtown asking-rent premium: +$114 (+5.8%).** Downtown
  1-bedroom asking rent **$2,083** vs City of Toronto **$1,969**
  (liv.rent, Oct 2026 — same source, same month).
- **Downtown sitting-tenant premium: +$281 (+16.0%).** Toronto
  Central 1-bedroom average **$2,042** vs Toronto CMA **$1,761**
  (CMHC, Oct 2025).
- **The gap inside downtown is bigger than the downtown premium:**
  1-bedroom sitting rents run from **$1,688** (North St. James Town)
  to **$2,484** (Waterfront Communities) — a **$796** spread
  (CMHC, Oct 2026).
- **Central rents eased in 2026:** Toronto Central 1-bedroom
  $1,968 (Oct 2024) → $2,042 (Oct 2025) → $2,004 (Oct 2026), CMHC.
- **Sharing is the biggest lever:** downtown shared rooms list at
  $1,100–$1,500 vs $2,083 solo — roughly **$783/month** less at the
  range midpoint, before utilities.
- **Rent is 70% of a solo downtown budget** ($2,957/month all-in in
  the modelled scenario).
- **Transit is capped, not a pass:** since 1 Sep 2026 the TTC caps
  adult fares at 47 paid rides — max **$155.10/month** (Adult
  12-Month Pass $143/month).

![Downtown rent by neighbourhood](visuals/downtown_rent_by_neighbourhood.png)

## 💰 Monthly budget scenarios

Modelled from sourced prices plus clearly labelled assumptions
(every line's basis is in `data/clean/fact_scenario_cost.csv`):

| Scenario | Monthly total |
|---|---:|
| Downtown shared room | $1,938.10 |
| City of Toronto solo 1-bedroom (asking rent) | $2,843.01 |
| Toronto Central solo 1-bedroom (sitting tenant) | $2,878.01 |
| Downtown solo 1-bedroom (asking rent) | $2,957.01 |
| Downtown solo 1-bedroom condo (leased, C01) | $3,349.01 |

![Scenario budgets](visuals/scenario_budgets.png)

Eating out assumes 4 inexpensive-restaurant meals/month at Numbeo's
$25 Toronto average — an assumption, not a sourced monthly spend,
and the dashboard includes a what-if slicer for it. Utilities,
internet, groceries, and eating-out prices are Toronto-wide or
Canada-wide figures, labelled as such; **only the rents are
downtown-specific** (see "What could not be sourced" in
[`SOURCES.md`](SOURCES.md)).

## 🧱 Data model

Star schema: three fact tables (`fact_cost_observation`,
`fact_scenario_cost`, `fact_grocery_price`) and five dimensions
(area, category, month, source, scenario). Details and
relationships in [`powerbi/data-model.md`](powerbi/data-model.md).

![Star schema diagram](visuals/data_model_diagram.png)

## 📐 DAX highlights

Full measure library in [`powerbi/measures.dax`](powerbi/measures.dax)
— scenario totals, category and rent share, cheapest-scenario
benchmarks, downtown premiums, neighbourhood spread, grocery-basket
change, and a what-if eating-out parameter. Example:

```dax
Downtown Asking Premium % =
DIVIDE ( [Downtown Asking Premium $], [City 1BR Asking Rent (Oct 2026)] )

Rent Share % =
DIVIDE (
    CALCULATE (
        [Scenario Monthly Total],
        fact_scenario_cost[category] = "Housing"
    ),
    [Scenario Monthly Total]
)
```

## 🖥️ Build the dashboard

1. Load `data/clean/*.csv` — steps and M code in
   [`powerbi/power-query.md`](powerbi/power-query.md).
2. Create relationships per [`powerbi/data-model.md`](powerbi/data-model.md).
3. Apply [`powerbi/theme.json`](powerbi/theme.json), add the measures
   from [`powerbi/measures.dax`](powerbi/measures.dax).
4. Build the five pages (Downtown at a glance · Rent by
   neighbourhood · Monthly budget scenarios · Groceries & eating
   out · Sources & methods) from
   [`powerbi/dashboard-build-guide.md`](powerbi/dashboard-build-guide.md).
5. Add screenshots to [`screenshots/`](screenshots/).

## 📁 Repository structure

```
├── data/
│   ├── raw/        # Sourced input CSVs (rents, living costs, grocery basket)
│   └── clean/      # Star-schema tables ready for Power BI
├── src/
│   └── build_dataset.py   # Regenerates clean tables, findings, charts
├── powerbi/
│   ├── data-model.md
│   ├── measures.dax
│   ├── power-query.md
│   ├── dashboard-build-guide.md
│   └── theme.json
├── visuals/        # Python data previews + model diagram (not Power BI output)
├── outputs/        # Computed key findings
├── screenshots/    # Power BI dashboard screenshots (to add after building)
├── SOURCES.md      # Every figure, cited with dates and geography
└── README.md
```

## 🔁 Reproduce the data

```bash
pip install -r requirements.txt
python3 src/build_dataset.py
```

This rebuilds `data/clean/*.csv`, `outputs/key_findings.md`, and the
preview charts from `data/raw/`.

## ⚠️ Honesty notes

- Asking rents (new leases) and sitting-tenant rents (CMHC) measure
  different things and are never mixed in one comparison.
- Shared-room downtown rents are listing **ranges**; the scenario
  uses the $1,300 midpoint and labels it.
- Numbeo figures are crowdsourced and Toronto-wide; grocery spending
  is Canada-wide; grocery shelf prices are national medians. All
  labelled in the data and in `SOURCES.md`.
- TRREB district rents come via a secondary summary of the TRREB
  report, named as such.

## 📄 Licence

MIT — see [`LICENSE`](LICENSE). Source data remains © its publishers
(CMHC, Statistics Canada, TTC, liv.rent, TRREB, Numbeo, and others
named in `SOURCES.md`).
