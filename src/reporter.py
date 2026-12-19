import base64
from datetime import date
from html import escape
from pathlib import Path

import pandas as pd

from src.visualizer import CHARTS_PATH

REPORT_PATH = Path(__file__).resolve().parent.parent / "reports" / "zomato_report.html"

STYLE = """
body { font-family: Arial, sans-serif; max-width: 900px; margin: 30px auto; padding: 0 15px; color: #222; }
h1 { border-bottom: 3px solid #cb202d; padding-bottom: 8px; }
h2 { margin-top: 40px; color: #cb202d; }
img { max-width: 100%; margin: 10px 0; }
table.data { border-collapse: collapse; margin: 10px 0 20px 0; font-size: 14px; }
table.data th, table.data td { border: 1px solid #ccc; padding: 5px 10px; text-align: right; }
table.data th { background: #f2f2f2; }
.note { color: #555; font-size: 14px; }
"""


def image_tag(filename, alt):
    path = Path(CHARTS_PATH) / filename
    if not path.exists():
        return f"<p class='note'>Chart not found: {escape(filename)}</p>"
    data = base64.b64encode(path.read_bytes()).decode()
    return f'<img src="data:image/png;base64,{data}" alt="{escape(alt)}">'


def table_html(table):
    if isinstance(table, pd.Series):
        table = table.to_frame()
    return table.round(2).to_html(classes="data")


def section(title, text, tables=(), chart=None):
    parts = [f"<h2>{title}</h2>", f"<p>{text}</p>"]
    if chart:
        parts.append(image_tag(*chart))
    for label, table in tables:
        parts.append(f"<h3>{label}</h3>")
        parts.append(table_html(table))
    return "\n".join(parts)


def strength(corr):
    size = abs(corr)
    word = "weak" if size < 0.3 else "moderate" if size < 0.6 else "strong"
    direction = "positive" if corr > 0 else "negative"
    return f"{word} {direction}"


def build_report(results, summary, output_path=REPORT_PATH):
    loc = results["locations"]
    area = results["area_ratings"]
    online = results["online"]
    booking = results["booking"]
    corr = results["corr"]
    cuisines = results["cuisines"]
    best_cuisines = results["best_cuisines"]
    types = results["types"]
    best_types = results["best_types"]
    chains = results["chains"]

    restaurants = summary["restaurants"]
    top10_share = loc.sum() / restaurants * 100
    unrated_share = summary["missing_ratings"] / restaurants * 100

    parts = [f"<h1>Bangalore Restaurants on Zomato: Analysis Report</h1>"]

    parts.append(section(
        "Summary",
        f"This report analyses {restaurants:,} restaurants in Bangalore. "
        f"{escape(str(loc.index[0]))} has the most restaurants ({loc.iloc[0]}). "
        f"Restaurants that take table bookings are rated higher and cost more. "
        f"{escape(str(cuisines.index[0]))} is the most common cuisine."))

    parts.append(f"""<h2>Data</h2>
<p>Source: Zomato Bangalore Restaurants, by Himanshu Poddar, via Kaggle
(https://www.kaggle.com/datasets/himanshupoddar/zomato-bangalore-restaurants).
Check the license on the Kaggle page before sharing this report.
The data was cleaned and changed as described below.</p>""")

    parts.append(f"""<h2>Cleaning summary</h2>
<ul>
<li>The file had {summary['raw_rows']:,} rows, but the same restaurant appeared several times.
After removing repeats, {restaurants:,} restaurants remain ({summary['repeated_removed']:,} repeated rows removed).</li>
<li>Ratings and costs were stored as text and were converted to numbers.</li>
<li>{summary['missing_ratings']:,} restaurants have no rating ({unrated_share:.0f}%). They were left empty, not filled in.</li>
<li>{summary['missing_costs']} restaurants have no cost. They were left empty.</li>
<li>Missing location, restaurant type and cuisine were labelled "Unknown" and left out of the rankings.</li>
</ul>""")

    parts.append(section(
        "Where the restaurants are",
        f"The 10 areas below hold {top10_share:.0f}% of all restaurants. "
        f"{escape(str(loc.index[0]))} is first with {loc.iloc[0]} restaurants.",
        [("Top 10 areas by number of restaurants", loc)],
        ("top_locations.png", "Top 10 areas by number of restaurants")))

    parts.append(section(
        "Best-rated areas",
        f"Among areas with at least 50 ratings, {escape(str(area.index[0]))} has the highest median rating "
        f"({area['median_rating'].iloc[0]}), based on {area['num_ratings'].iloc[0]} ratings. "
        "The chart shows the areas with the most ratings (areas with at least 50 ratings). "
        "The table shows the best-rated areas.",
        [("Best-rated areas", area)],
        ("best_rated_locations.png", "Areas with the most ratings")))

    parts.append(section(
        "Online ordering",
        f"Restaurants with online ordering have a median rating of {online.loc['Yes', 'median_rating']}, "
        f"against {online.loc['No', 'median_rating']} for those without. The gap is small. "
        "The chart shows how many rated restaurants are in each group.",
        [("Ratings by online ordering", online)],
        ("online_order.png", "Rated restaurants with and without online ordering")))

    parts.append(section(
        "Table booking",
        f"Restaurants that take bookings have a median rating of {booking.loc['Yes', 'median_rating']} "
        f"and a median cost for two of {booking.loc['Yes', 'median_cost']:.0f}. "
        f"Those without have {booking.loc['No', 'median_rating']} and {booking.loc['No', 'median_cost']:.0f}.",
        [("Rating and cost by table booking", booking)]))

    parts.append(section(
        "Cost and rating",
        f"The Spearman correlation between cost for two and rating is {corr:.2f}, a {strength(corr)} relationship. "
        "Higher-priced restaurants tend to rate somewhat higher, but cost explains only a small part of the rating.",
        chart=("cost_vs_rating.png", "Cost for two against rating")))

    parts.append(section(
        "Cuisines",
        f"{escape(str(cuisines.index[0]))} is the most common cuisine ({cuisines.iloc[0]:,} restaurants). "
        f"Among cuisines with at least 50 ratings, {escape(str(best_cuisines.index[0]))} has the highest median rating "
        f"({best_cuisines['median_rating'].iloc[0]}).",
        [("Most common cuisines", cuisines), ("Best-rated cuisines", best_cuisines)],
        ("top_cuisines.png", "Top 10 cuisines by number of restaurants")))

    parts.append(section(
        "Restaurant types",
        f"{escape(str(types.index[0]))} is the most common type ({types.iloc[0]:,} restaurants). "
        f"Among types with at least 50 ratings, {escape(str(best_types.index[0]))} has the highest median rating "
        f"({best_types['median_rating'].iloc[0]}). "
        "The chart shows the number of ratings for each type (types with at least 50 ratings).",
        [("Most common types", types), ("Best-rated types", best_types)],
        ("restaurant_types.png", "Number of ratings by restaurant type")))

    parts.append(section(
        "Restaurant brands",
        f"{escape(str(chains.index[0]))} has the most outlets in the data ({chains['num_url'].iloc[0]}). "
        "An outlet is one restaurant location listed on Zomato. Outlets are grouped by exact name.",
        [("Brands with the most outlets", chains)],
        ("top_brands.png", "Top 10 restaurant brands by number of outlets")))

    parts.append(f"""<h2>Limits</h2>
<ul>
<li>The data is one snapshot of Bangalore with no dates, so no trends over time can be shown.</li>
<li>{unrated_share:.0f}% of restaurants have no rating and are left out of every rating result.</li>
<li>Rankings by rating use only areas, cuisines and types with at least 50 ratings.</li>
<li>These results show links between things, not causes.</li>
<li>Brands are grouped by exact name, so a brand spelled two ways is counted as two.</li>
</ul>""")

    html = (f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>Zomato Bangalore Report</title>"
            f"<style>{STYLE}</style></head><body>" + "\n".join(parts) + "</body></html>")

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html, encoding="utf-8")
    print("Report saved to:", output_path)
    return output_path