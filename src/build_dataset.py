"""Build the Power BI star schema for the downtown Toronto cost-of-living project.

Reads the sourced raw CSVs in data/raw/, writes cleaned dimension/fact
tables to data/clean/, computed findings to outputs/key_findings.md, and
preview charts + a data-model diagram to visuals/.

Every figure traces to a source in SOURCES.md. Scenario budgets combine
sourced prices with clearly labelled assumptions (see SCENARIO_LINES).
Run:  python3 src/build_dataset.py
"""
from __future__ import annotations

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
CLEAN = ROOT / "data" / "clean"
VISUALS = ROOT / "visuals"
OUTPUTS = ROOT / "outputs"

# Colour palette shared with the Power BI theme (powerbi/theme.json)
COLOURS = {
    "navy": "#12263A",
    "teal": "#0E7C7B",
    "coral": "#E4572E",
    "amber": "#F2A93B",
    "plum": "#6C3483",
    "sky": "#3E92CC",
    "green": "#4C956C",
    "grey": "#8A94A6",
}

SOURCE_META = {
    "CMHC Rental Market Survey Toronto Central": (
        "Official survey", "Toronto Central (downtown zone)",
        "https://www03.cmhc-schl.gc.ca/hmip-pimh/en/TableMapChart/TableCategory?geographyType=SurveyZone&geographyId=227001&categoryLevel1=Primary%20Rental%20Market&categoryLevel2=Average%20Rent%20%28%24%29"),
    "CMHC Rental Market Survey Toronto CMA": (
        "Official survey", "Toronto CMA",
        "https://www03.cmhc-schl.gc.ca/hmip-pimh/en/TableMapChart/TableMatchingCriteria?GeographyType=MetropolitanMajorArea&GeographyId=2270&CategoryLevel1=Primary+Rental+Market&CategoryLevel2=Average+Rent+%28%24%29&ColumnField=2&RowField=TIMESERIES"),
    "liv.rent Ontario Rent Report": (
        "Listings report", "Downtown Toronto / City of Toronto",
        "http://liv.rent/blog/renters/buy-or-rent-condo-townhouse-house-toronto/"),
    "Rentals.ca / Urbanation National Rent Report": (
        "Listings report", "Toronto",
        "https://tawasulnews.com/en/story/rentals-ca-canada-average-rent-2074-ottawa-2157-nov-2025"),
    "Statistics Canada table 46-10-0092-01": (
        "Official statistics", "Toronto CMA",
        "https://wealthnorth.ca/personal-finance/cost-of-living/cost-of-living-toronto/"),
    "TRREB Rental Market Report Q2 2026": (
        "Industry report (via secondary summary)", "Toronto districts",
        "https://www.jatindua.com/average-rent-toronto-2027/"),
    "Moving2Canada shared-room guide": (
        "Guide (listings-based)", "Downtown Toronto",
        "https://moving2canada.com/living/accommodation/cost-rent-room-shared-house-canada/"),
    "CanadaSmarts Canada Student Costs 2026": (
        "Guide", "Downtown Toronto / outer boroughs",
        "https://canadasmarts.com/rent-prices-canada-students-2026/"),
    "Statistics Canada Survey of Household Spending 2023": (
        "Official statistics", "Canada",
        "https://wealthnorth.ca/personal-finance/cost-of-living/average-grocery-bill-canada/"),
    "Remitbee average grocery cost 2026": (
        "Guide (StatCan-based)", "Canada",
        "https://www.remitbee.com/blog/immigration/visiting-canada/average-grocery-cost-canada"),
    "Expat.com Toronto guide": (
        "Guide", "Toronto",
        "https://www.expat.com/en/guide/north-america/canada/toronto/"),
    "Numbeo Toronto": (
        "Crowdsourced", "Toronto (city-wide, not downtown-specific)",
        "https://www.numbeo.com/cost-of-living/in/Toronto"),
    "TTC fares and passes official page": (
        "Official fares", "Toronto",
        "https://pw.ttc.ca/Fares-and-passes"),
    "Statistics Canada table 18-10-0002-01": (
        "Official statistics", "Canada (national median prices)",
        "https://www.renardocuisine.com/reports/cost-of-cooking-2026/"),
}

# Scenario budget lines. amount = sourced price or labelled assumption.
# (scenario, category, line_item, amount_cad, basis)
NON_RENT_SOLO = [
    ("Food", "Groceries", 383.00,
     "Statistics Canada Survey of Household Spending 2023, one-person household (Canada-wide)"),
    ("Utilities", "Basic utilities (85 m2)", 165.08,
     "Numbeo Toronto average, 5 Dec 2026 (city-wide, crowdsourced)"),
    ("Utilities", "Broadband internet", 70.83,
     "Numbeo Toronto average, 5 Dec 2026 (city-wide, crowdsourced)"),
    ("Transport", "TTC (monthly fare cap)", 155.10,
     "TTC: 47 paid fares x $3.30 cap from 1 Sep 2026 (maximum monthly spend)"),
    ("Food", "Eating out (4 inexpensive meals)", 100.00,
     "ASSUMPTION: 4 meals/month x $25 Numbeo Toronto average inexpensive-restaurant meal"),
]
SCENARIOS = [
    ("Downtown shared room", "Downtown Toronto",
     "Room in a shared house; utilities/internet excluded (often included in room rent, varies by listing)",
     [("Housing", "Shared room rent (range midpoint)", 1300.00,
       "Midpoint of $1,100-$1,500 downtown shared-room range (Moving2Canada Apr 2025; CanadaSmarts 2026)"),
      ("Food", "Groceries", 383.00, NON_RENT_SOLO[0][3]),
      ("Transport", "TTC (monthly fare cap)", 155.10, NON_RENT_SOLO[3][3]),
      ("Food", "Eating out (4 inexpensive meals)", 100.00, NON_RENT_SOLO[4][3])]),
    ("Downtown solo 1-bedroom (asking rent)", "Downtown Toronto",
     "New lease at downtown average asking rent",
     [("Housing", "1-bedroom rent (asking)", 2083.00,
       "liv.rent Oct 2026 downtown unfurnished 1-bedroom average asking rent")] + NON_RENT_SOLO),
    ("Downtown solo 1-bedroom condo (leased, C01)", "Downtown core (TRREB C01)",
     "Condo leased through MLS in the downtown core district",
     [("Housing", "1-bedroom condo rent (leased)", 2475.00,
       "TRREB Q2 2026 average leased condo 1-bedroom, district C01")] + NON_RENT_SOLO),
    ("Toronto Central solo 1-bedroom (sitting tenant)", "Toronto Central",
     "Purpose-built rental at sitting-tenant average rent",
     [("Housing", "1-bedroom rent (sitting tenant)", 2004.00,
       "CMHC Oct 2026 Toronto Central average 1-bedroom rent")] + NON_RENT_SOLO),
    ("City of Toronto solo 1-bedroom (asking rent)", "City of Toronto",
     "Comparison: city-wide average asking rent, same non-rent lines",
     [("Housing", "1-bedroom rent (asking)", 1969.00,
       "liv.rent Oct 2026 City of Toronto unfurnished 1-bedroom average asking rent")] + NON_RENT_SOLO),
]


def load_raw() -> pd.DataFrame:
    frames = []
    for name in ("rent_observations.csv", "living_cost_observations.csv"):
        frames.append(pd.read_csv(RAW / name, dtype=str))
    df = pd.concat(frames, ignore_index=True)
    for col in ("monthly_cost_cad", "cost_low_cad", "cost_high_cad"):
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["period_start"] = pd.to_datetime(df["period_start"])
    # Midpoint only where a range was published and no single figure exists.
    df["cost_midpoint_cad"] = df["monthly_cost_cad"].fillna(
        (df["cost_low_cad"] + df["cost_high_cad"]) / 2)
    return df


def build_dimensions(df: pd.DataFrame):
    dim_area = (df[["area", "area_type", "is_downtown"]]
                .drop_duplicates().sort_values(["is_downtown", "area"],
                                               ascending=[False, True])
                .reset_index(drop=True))
    dim_area.insert(0, "area_key", range(1, len(dim_area) + 1))

    dim_category = (df[["category", "subcategory", "item"]]
                    .drop_duplicates()
                    .sort_values(["category", "subcategory", "item"])
                    .reset_index(drop=True))
    dim_category.insert(0, "category_key", range(1, len(dim_category) + 1))

    months = sorted(df["period_start"].dt.to_period("M").unique())
    dim_month = pd.DataFrame({
        "month_key": [int(p.strftime("%Y%m")) for p in months],
        "month_start": [p.to_timestamp().date().isoformat() for p in months],
        "year": [p.year for p in months],
        "month_number": [p.month for p in months],
        "month_name": [p.strftime("%B") for p in months],
        "year_month_label": [p.strftime("%b %Y") for p in months],
    })

    sources = sorted(df["source_name"].unique())
    dim_source = pd.DataFrame([
        {"source_key": i + 1, "source_name": s,
         "source_type": SOURCE_META.get(s, ("", "", ""))[0],
         "geography_scope": SOURCE_META.get(s, ("", "", ""))[1],
         "source_url": SOURCE_META.get(s, ("", "", ""))[2],
         "accessed_date": "2026-12-14"}
        for i, s in enumerate(sources)])
    return dim_area, dim_category, dim_month, dim_source


def build_fact(df, dim_area, dim_category, dim_source):
    fact = df.merge(dim_area, on=["area", "area_type", "is_downtown"], how="left")
    fact = fact.merge(dim_category, on=["category", "subcategory", "item"], how="left")
    fact = fact.merge(dim_source[["source_key", "source_name"]],
                      on="source_name", how="left")
    fact["month_key"] = fact["period_start"].dt.strftime("%Y%m").astype(int)
    fact = fact.sort_values(["period_start", "category", "area", "item"]).reset_index(drop=True)
    fact.insert(0, "observation_key", range(1, len(fact) + 1))
    return fact[["observation_key", "area_key", "category_key", "month_key",
                 "source_key", "period_label", "monthly_cost_cad",
                 "cost_low_cad", "cost_high_cad", "cost_midpoint_cad",
                 "basis", "notes"]]


def build_scenarios():
    dim_scenario = pd.DataFrame([
        {"scenario_key": i + 1, "scenario_name": name, "area_label": area,
         "scenario_notes": notes}
        for i, (name, area, notes, _) in enumerate(SCENARIOS)])
    # Category is kept as a grouping label on the fact table itself:
    # dim_category is item-grained, so a category_key here would point at
    # an arbitrary item row. Scenario visuals group by this column.
    rows = []
    for i, (name, _area, _notes, lines) in enumerate(SCENARIOS):
        for category, line_item, amount, basis in lines:
            rows.append({"scenario_key": i + 1, "category": category,
                         "line_item": line_item, "monthly_cost_cad": amount,
                         "basis": basis})
    fact_scenario = pd.DataFrame(rows)
    fact_scenario.insert(0, "scenario_line_key", range(1, len(fact_scenario) + 1))
    return dim_scenario, fact_scenario


def build_grocery_fact():
    basket = pd.read_csv(RAW / "grocery_basket.csv")
    rows = []
    for _, r in basket.iterrows():
        for month_key, label, price in (
                (202501, "Jan 2025", r["price_jan2025_cad"]),
                (202601, "Jan 2026", r["price_jan2026_cad"])):
            rows.append({"item": r["item"], "month_key": month_key,
                         "period_label": label, "price_cad": price,
                         "source_name": r["source_name"], "notes": r["notes"]})
    fact = pd.DataFrame(rows).sort_values(["item", "month_key"]).reset_index(drop=True)
    fact.insert(0, "grocery_price_key", range(1, len(fact) + 1))
    return fact


def money(x: float) -> str:
    return f"${x:,.2f}" if x % 1 else f"${x:,.0f}"


def write_findings(df: pd.DataFrame, dim_scenario, fact_scenario):
    def obs(area, item, period_label):
        m = df[(df.area == area) & (df.item == item)
               & (df.period_label == period_label)]
        return float(m.iloc[0]["monthly_cost_cad"])

    downtown_asking = obs("Downtown Toronto", "1 bedroom", "Oct 2026")
    city_asking = obs("City of Toronto", "1 bedroom", "Oct 2026")
    central_2025 = obs("Toronto Central", "1 bedroom", "Oct 2025")
    cma_2025 = obs("Toronto CMA", "1 bedroom", "Oct 2025")
    central_2024 = obs("Toronto Central", "1 bedroom", "Oct 2024")
    central_2026 = obs("Toronto Central", "1 bedroom", "Oct 2026")
    nbhd = df[(df.area_type == "Downtown neighbourhood")
              & (df.item == "1 bedroom")].sort_values("monthly_cost_cad")
    cheapest, priciest = nbhd.iloc[0], nbhd.iloc[-1]
    totals = (fact_scenario.groupby("scenario_key")["monthly_cost_cad"].sum()
              .rename("total").reset_index()
              .merge(dim_scenario, on="scenario_key")
              .sort_values("total"))
    solo = totals[totals.scenario_name.str.contains("asking rent")
                  & totals.scenario_name.str.contains("Downtown")].iloc[0]
    rent_share = downtown_asking / solo["total"] * 100

    lines = [
        "# Key findings — Cost of Living in Downtown Toronto (Power BI)",
        "",
        "All amounts CAD/month unless stated. Computed by "
        "`src/build_dataset.py` from the sourced raw data; full citations "
        "in `SOURCES.md`.",
        "",
        f"- **Downtown asking rent premium (same source, same month):** "
        f"downtown 1-bedroom asking rent {money(downtown_asking)} vs "
        f"City of Toronto {money(city_asking)} in Oct 2026 (liv.rent) — "
        f"a premium of {money(downtown_asking - city_asking)} "
        f"({(downtown_asking / city_asking - 1) * 100:.1f}%).",
        f"- **Downtown sitting-tenant premium:** Toronto Central 1-bedroom "
        f"average rent {money(central_2025)} vs Toronto CMA {money(cma_2025)} "
        f"in Oct 2025 (CMHC) — {money(central_2025 - cma_2025)} "
        f"({(central_2025 / cma_2025 - 1) * 100:.1f}%) more downtown.",
        f"- **Neighbourhood spread downtown (CMHC, Oct 2026, 1-bedroom "
        f"sitting rents):** {cheapest['area']} {money(cheapest['monthly_cost_cad'])} "
        f"to {priciest['area']} {money(priciest['monthly_cost_cad'])} — a "
        f"{money(priciest['monthly_cost_cad'] - cheapest['monthly_cost_cad'])} "
        f"gap inside downtown itself.",
        f"- **Toronto Central rents eased in 2026:** 1-bedroom average "
        f"{money(central_2024)} (Oct 2024) → {money(central_2025)} "
        f"(Oct 2025) → {money(central_2026)} (Oct 2026), CMHC.",
        "- **Sharing is the biggest lever:** downtown shared rooms list at "
        "$1,100–$1,500 (midpoint $1,300) vs $2,083 for a solo downtown "
        "1-bedroom asking rent — about $783/month less before utilities.",
        f"- **Rent dominates a solo downtown budget:** in the downtown "
        f"solo scenario ({money(solo['total'])}/month all-in), rent alone "
        f"is {rent_share:.0f}% of the total.",
        "- **Transit is capped, not a pass:** since 1 Sep 2026 the TTC "
        "caps adult fares at 47 paid rides/month — a maximum of "
        "$155.10/month at the $3.30 fare (Adult 12-Month Pass: $143/month).",
        "",
        "## Scenario budgets (modelled from sourced prices + labelled assumptions)",
        "",
        "| Scenario | Monthly total |",
        "|---|---:|",
    ]
    for _, r in totals.iterrows():
        lines.append(f"| {r['scenario_name']} | {money(r['total'])} |")
    lines += [
        "",
        "Scenario line items and their basis are in "
        "`data/clean/fact_scenario_cost.csv`. Eating out assumes 4 "
        "inexpensive-restaurant meals/month at Numbeo's $25 Toronto "
        "average — an assumption, not a sourced monthly spend. Utilities, "
        "internet, groceries, and eating-out prices are Toronto-wide or "
        "Canada-wide figures, labelled as such; only the rents are "
        "downtown-specific.",
    ]
    (OUTPUTS / "key_findings.md").write_text("\n".join(lines) + "\n")
    return totals


def charts(df, dim_scenario, fact_scenario):
    plt.rcParams.update({"font.family": "DejaVu Sans", "axes.edgecolor": "#CCCCCC"})
    nbhd = (df[(df.area_type == "Downtown neighbourhood")
               & (df.item == "1 bedroom")]
            .sort_values("monthly_cost_cad"))
    fig, ax = plt.subplots(figsize=(10, 5.2))
    colours = [COLOURS["teal"] if v < 2000 else
               COLOURS["amber"] if v < 2300 else COLOURS["coral"]
               for v in nbhd["monthly_cost_cad"]]
    bars = ax.barh(nbhd["area"], nbhd["monthly_cost_cad"], color=colours)
    ax.bar_label(bars, fmt="$%d", padding=4, fontsize=9)
    ax.set_xlim(0, nbhd["monthly_cost_cad"].max() * 1.18)
    ax.set_xlabel("Average 1-bedroom rent, CAD/month (CMHC, Oct 2026, sitting tenants)")
    ax.set_title("Downtown Toronto rents by neighbourhood", fontsize=14,
                 fontweight="bold", color=COLOURS["navy"], loc="left")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(VISUALS / "downtown_rent_by_neighbourhood.png", dpi=200)
    plt.close(fig)

    pivot = (fact_scenario.merge(dim_scenario, on="scenario_key")
             .pivot_table(index="scenario_name", columns="category",
                          values="monthly_cost_cad", aggfunc="sum")
             .fillna(0))
    order = pivot.sum(axis=1).sort_values().index
    pivot = pivot.loc[order]
    cat_colours = {"Housing": COLOURS["navy"], "Food": COLOURS["coral"],
                   "Utilities": COLOURS["amber"], "Transport": COLOURS["teal"]}
    fig, ax = plt.subplots(figsize=(10, 5.2))
    left = pd.Series(0.0, index=pivot.index)
    for cat in ["Housing", "Food", "Utilities", "Transport"]:
        if cat in pivot:
            ax.barh(pivot.index, pivot[cat], left=left, label=cat,
                    color=cat_colours[cat])
            left += pivot[cat]
    for i, total in enumerate(pivot.sum(axis=1)):
        ax.text(total + 60, i, f"${total:,.0f}", va="center", fontsize=10,
                fontweight="bold")
    ax.set_xlim(0, pivot.sum(axis=1).max() * 1.16)
    ax.set_xlabel("Modelled monthly cost, CAD (sourced prices + labelled assumptions)")
    ax.set_title("Monthly budget scenarios: downtown vs city-wide",
                 fontsize=14, fontweight="bold", color=COLOURS["navy"], loc="left")
    ax.legend(frameon=False, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.13))
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(VISUALS / "scenario_budgets.png", dpi=200)
    plt.close(fig)


def schema_diagram():
    fig, ax = plt.subplots(figsize=(11, 6.4))
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 6.4)
    ax.axis("off")
    boxes = {
        # name: (x, y, w, h, colour, lines)
        "dim_area": (0.3, 4.3, 2.6, 1.7, COLOURS["teal"],
                     ["dim_area", "area_key (PK)", "area · area_type", "is_downtown"]),
        "dim_category": (0.3, 2.1, 2.6, 1.7, COLOURS["sky"],
                         ["dim_category", "category_key (PK)", "category", "subcategory · item"]),
        "dim_month": (0.3, 0.2, 2.6, 1.5, COLOURS["green"],
                      ["dim_month", "month_key (PK)", "month_start · year", "month_name"]),
        "dim_source": (8.1, 4.3, 2.6, 1.7, COLOURS["plum"],
                       ["dim_source", "source_key (PK)", "source_name · type", "geography_scope · url"]),
        "dim_scenario": (8.1, 2.1, 2.6, 1.7, COLOURS["amber"],
                         ["dim_scenario", "scenario_key (PK)", "scenario_name", "area_label · notes"]),
        "fact_cost_observation": (3.9, 3.4, 3.2, 2.6, COLOURS["navy"],
                                  ["fact_cost_observation", "observation_key (PK)",
                                   "area_key · category_key", "month_key · source_key",
                                   "monthly_cost_cad", "cost_low/high/midpoint_cad",
                                   "basis · notes"]),
        "fact_scenario_cost": (3.9, 0.4, 3.2, 2.3, COLOURS["coral"],
                               ["fact_scenario_cost", "scenario_line_key (PK)",
                                "scenario_key (FK)", "category · line_item",
                                "monthly_cost_cad · basis"]),
    }
    for _name, (x, y, w, h, colour, lines) in boxes.items():
        from matplotlib.patches import FancyBboxPatch
        ax.add_patch(FancyBboxPatch((x, y), w, h, facecolor=colour,
                                   edgecolor="white", linewidth=2,
                                   boxstyle="round,pad=0.02,rounding_size=0.08"))
        for i, line in enumerate(lines):
            ax.text(x + w / 2, y + h - 0.32 - i * 0.34, line, ha="center",
                    va="center", color="white",
                    fontsize=10.5 if i == 0 else 8.5,
                    fontweight="bold" if i == 0 else "normal")
    def link(x1, y1, x2, y2):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="->", color="#555555", lw=1.4))
    link(2.9, 5.1, 3.9, 5.4)   # dim_area -> fact_cost
    link(2.9, 3.0, 3.9, 4.4)   # dim_category -> fact_cost
    link(2.9, 1.0, 3.9, 3.6)   # dim_month -> fact_cost
    link(8.1, 5.1, 7.1, 5.4)   # dim_source -> fact_cost
    link(8.1, 3.0, 7.1, 1.9)   # dim_scenario -> fact_scenario
    ax.set_title("Star schema — downtown Toronto cost of living (Power BI)",
                 fontsize=14, fontweight="bold", color=COLOURS["navy"], loc="left")
    fig.tight_layout()
    fig.savefig(VISUALS / "data_model_diagram.png", dpi=200)
    plt.close(fig)


def main():
    for d in (CLEAN, VISUALS, OUTPUTS):
        d.mkdir(parents=True, exist_ok=True)
    df = load_raw()
    dim_area, dim_category, dim_month, dim_source = build_dimensions(df)
    fact = build_fact(df, dim_area, dim_category, dim_source)
    dim_scenario, fact_scenario = build_scenarios()
    fact_grocery = build_grocery_fact()

    tables = {
        "dim_area": dim_area, "dim_category": dim_category,
        "dim_month": dim_month, "dim_source": dim_source,
        "dim_scenario": dim_scenario,
        "fact_cost_observation": fact,
        "fact_scenario_cost": fact_scenario,
        "fact_grocery_price": fact_grocery,
    }
    for name, table in tables.items():
        table.to_csv(CLEAN / f"{name}.csv", index=False,
                     quoting=csv.QUOTE_MINIMAL)
        print(f"{name}: {len(table)} rows")

    totals = write_findings(df, dim_scenario, fact_scenario)
    print(totals[["scenario_name", "total"]].to_string(index=False))
    charts(df, dim_scenario, fact_scenario)
    schema_diagram()
    print("Wrote outputs/key_findings.md and visuals/*.png")


if __name__ == "__main__":
    main()
