# Key findings — Cost of Living in Downtown Toronto (Power BI)

All amounts CAD/month unless stated. Computed by `src/build_dataset.py` from the sourced raw data; full citations in `SOURCES.md`.

- **Downtown asking rent premium (same source, same month):** downtown 1-bedroom asking rent $2,083 vs City of Toronto $1,969 in Oct 2026 (liv.rent) — a premium of $114 (5.8%).
- **Downtown sitting-tenant premium:** Toronto Central 1-bedroom average rent $2,042 vs Toronto CMA $1,761 in Oct 2025 (CMHC) — $281 (16.0%) more downtown.
- **Neighbourhood spread downtown (CMHC, Oct 2026, 1-bedroom sitting rents):** North St. James Town $1,688 to Waterfront Communities-The Island $2,484 — a $796 gap inside downtown itself.
- **Toronto Central rents eased in 2026:** 1-bedroom average $1,968 (Oct 2024) → $2,042 (Oct 2025) → $2,004 (Oct 2026), CMHC.
- **Sharing is the biggest lever:** downtown shared rooms list at $1,100–$1,500 (midpoint $1,300) vs $2,083 for a solo downtown 1-bedroom asking rent — about $783/month less before utilities.
- **Rent dominates a solo downtown budget:** in the downtown solo scenario ($2,957.01/month all-in), rent alone is 70% of the total.
- **Transit is capped, not a pass:** since 1 Sep 2026 the TTC caps adult fares at 47 paid rides/month — a maximum of $155.10/month at the $3.30 fare (Adult 12-Month Pass: $143/month).

## Scenario budgets (modelled from sourced prices + labelled assumptions)

| Scenario | Monthly total |
|---|---:|
| Downtown shared room | $1,938.10 |
| City of Toronto solo 1-bedroom (asking rent) | $2,843.01 |
| Toronto Central solo 1-bedroom (sitting tenant) | $2,878.01 |
| Downtown solo 1-bedroom (asking rent) | $2,957.01 |
| Downtown solo 1-bedroom condo (leased, C01) | $3,349.01 |

Scenario line items and their basis are in `data/clean/fact_scenario_cost.csv`. Eating out assumes 4 inexpensive-restaurant meals/month at Numbeo's $25 Toronto average — an assumption, not a sourced monthly spend. Utilities, internet, groceries, and eating-out prices are Toronto-wide or Canada-wide figures, labelled as such; only the rents are downtown-specific.
