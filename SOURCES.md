# Sources

Every figure in this project traces to one of the sources below. All
amounts are Canadian dollars (CAD). **Accessed: 14 December 2026**
(existing-project figures were accessed 16 November 2026 and are
labelled with their reference periods). Where a figure comes from a
secondary summary of a primary source, both are named.

**Geography honesty:** only the rents are downtown-specific.
Utilities, internet, mobile, and eating-out prices are Toronto-wide
(Numbeo, crowdsourced); grocery spending is Canada-wide (Statistics
Canada) or a Toronto guide estimate; grocery shelf prices are
national medians. Each row in the data carries its geography in
`dim_area` / `dim_source[geography_scope]`.

## Downtown rents — CMHC neighbourhood data (sitting tenants)

**CMHC Rental Market Survey, Toronto (Central) zone** — purpose-built
rental apartments, average rents by neighbourhood.

October 2026, 1 bedroom: Bay Street Corridor $2,458 ·
Waterfront Communities-The Island $2,484 · Church-Yonge Corridor
$1,943 · Kensington-Chinatown $1,859 · Cabbagetown-South St. James
Town $1,862 · Moss Park/Regent Park $2,049 · North St. James Town
$1,688 · Rosedale $2,008 · University/Annex $2,039 ·
Toronto Central (all) studio $1,565 / 1 bedroom $2,004 /
2 bedroom $2,708.
Toronto Central 1 bedroom history: Oct 2024 $1,968 · Oct 2025 $2,042 ·
Oct 2026 $2,004. Reliability grades (a excellent → d use with
caution) are in the raw data notes.

- <https://www03.cmhc-schl.gc.ca/hmip-pimh/en/TableMapChart/TableCategory?geographyType=SurveyZone&geographyId=227001&categoryLevel1=Primary%20Rental%20Market&categoryLevel2=Average%20Rent%20%28%24%29>
- Historical series: <https://www03.cmhc-schl.gc.ca/hmip-pimh/en/TableMapChart/TableMatchingCriteria?GeographyType=SurveyZone&GeographyId=227001&CategoryLevel1=Primary%20Rental%20Market&CategoryLevel2=Average%20Rent%20%28%24%29&ColumnField=2&RowField=TIMESERIES>

**CMHC Rental Market Survey, October 2025, Toronto CMA** (comparison):
studio $1,491 · 1 bedroom $1,761 (median $1,780) · 2 bedroom $2,045.

- <https://www03.cmhc-schl.gc.ca/hmip-pimh/en/TableMapChart/TableMatchingCriteria?GeographyType=MetropolitanMajorArea&GeographyId=2270&CategoryLevel1=Primary+Rental+Market&CategoryLevel2=Average+Rent+%28%24%29&ColumnField=2&RowField=TIMESERIES>

## Downtown rents — asking rents (new leases)

**liv.rent Ontario Rent Report, October 2026** — average asking rents,
unfurnished, all home types: Downtown Toronto 1 bedroom $2,083,
2 bedroom $2,825; City of Toronto 1 bedroom $1,969 (down 3.7% from
$2,044 in Oct 2025).

- <http://liv.rent/blog/renters/buy-or-rent-condo-townhouse-house-toronto/>

**Rentals.ca / Urbanation National Rent Report:** Toronto 1 bedroom
asking rent $2,222 (Nov 2025).

- As covered by Tawasul News, 20 Jan 2026:
  <https://tawasulnews.com/en/story/rentals-ca-canada-average-rent-2074-ottawa-2157-nov-2025>

**Statistics Canada, table 46-10-0092-01 (asking rents), Q2 2026,**
Toronto CMA: 1 bedroom $2,090; room in a shared unit $840.
Via WealthNorth (verified against Statistics Canada):

- <https://wealthnorth.ca/personal-finance/cost-of-living/cost-of-living-toronto/>

**TRREB Rental Market Report Q2 2026** — average leased condo
1-bedroom rents: downtown core district C01 $2,475 · district C08
$2,269 · City of Toronto $2,316. Via secondary summary:

- <https://www.jatindua.com/average-rent-toronto-2027/>

## Shared rooms

- Moving2Canada (listings, April 2025): downtown Toronto room in a
  shared house $1,100–$1,500.
  <https://moving2canada.com/living/accommodation/cost-rent-room-shared-house-canada/>
- CanadaSmarts, "Canada Student Costs 2026": downtown shared room
  $1,100–$1,500; outer boroughs $850–$1,050.
  <https://canadasmarts.com/rent-prices-canada-students-2026/>

## Groceries

- **Statistics Canada, Survey of Household Spending (2023):**
  one-person household $4,595/year on food from stores ($383/month),
  Canada-wide. Via WealthNorth (verified against Statistics Canada):
  <https://wealthnorth.ca/personal-finance/cost-of-living/average-grocery-bill-canada/>
- **Remitbee (2026):** $310–$320 per person per month (2023 spending
  adjusted for grocery inflation).
  <https://www.remitbee.com/blog/immigration/visiting-canada/average-grocery-cost-canada>
- **Expat.com Toronto guide (Dec 2025):** single-person groceries
  $350–$550/month.
  <https://www.expat.com/en/guide/north-america/canada/toronto/>
- **Statistics Canada, table 18-10-0002-01** (average retail food
  prices), national median prices, Jan 2025 → Jan 2026, 15-staple
  basket, as compiled by Renardo Cuisine:
  <https://www.renardocuisine.com/reports/cost-of-cooking-2026/>

## Transit — TTC (official)

Adult fare $3.30 by PRESTO or tap ($3.35 cash). From **1 September
2026**, monthly fare capping replaced most monthly passes: after 47
paid fares in a calendar month the rest are free — a maximum adult
spend of $155.10/month. Adult 12-Month Pass $143/month and
Post-Secondary Monthly Pass $128.15 are still sold.

- <https://pw.ttc.ca/Fares-and-passes>

## Utilities, internet, mobile, eating out — Numbeo (Toronto-wide)

**Numbeo, Toronto, last update 5 December 2026** (crowdsourced;
city-wide, not downtown-specific): basic utilities for an 85 m²
apartment $165.08 (range $130–$350) · broadband internet $70.83
($50–$110.83) · mobile plan with 10GB+ data $45.16 ($30–$70) ·
meal at an inexpensive restaurant $25 ($18–$40) · fast-food combo
$15 ($15–$17) · cappuccino $5.86 ($3–$8) · meal for two, mid-range
three courses $110 ($70–$160).

- <https://www.numbeo.com/cost-of-living/in/Toronto>

## What could not be sourced downtown-specifically

- Utilities, internet, mobile, and restaurant prices: no official
  downtown-only series exists; Numbeo Toronto-wide crowdsourced
  averages are used and labelled.
- Grocery spending: Statistics Canada publishes Canada-wide household
  spending, not a downtown Toronto figure.
- Grocery shelf prices: Statistics Canada publishes national medians
  in table 18-10-0002-01, not Toronto prices.
- Shared-room rents downtown are listing ranges, not averages; the
  scenario budget uses the $1,300 midpoint and says so.
