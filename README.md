# Bangalore Restaurants Analysis (Zomato)

A Python project that loads a Zomato restaurant dataset for Bangalore, cleans it, analyses it, draws charts and builds an HTML report.

## Questions answered
1. Which areas have the most restaurants?
2. Which areas are best rated?
3. Does online ordering go with higher ratings?
4. Does table booking go with higher ratings and cost?
5. How are cost and rating related?
6. Which cuisines are most common, and which are best rated?
7. Which restaurant types are most common, and which are best rated?
8. Which restaurant brands have the most outlets?

## Key findings
- Whitefield has the most restaurants (884). The top 10 areas hold about 48% of all restaurants.
- Among areas with at least 50 ratings, Lavelle Road has the highest median rating (4.2), based on 51 ratings.
- Online ordering makes only a small difference (median rating 3.7 with, 3.6 without).
- Restaurants that take table bookings have a median rating of 4.1 and a median cost for two of ₹1,200, against 3.6 and ₹400 for those that don't.
- Cost and rating have a weak positive relationship (Spearman correlation 0.28).
- North Indian is the most common cuisine (5,017 restaurants). Mediterranean, European and Asian have the highest median rating (4.2).
- Quick Bites is the most common restaurant type (5,386). Fine Dining and Pub have the highest median rating (4.2).
- Cafe Coffee Day has the most outlets (54).

## Data
**Source:** Zomato Bangalore Restaurants, by Himanshu Poddar, on Kaggle:
https://www.kaggle.com/datasets/himanshupoddar/zomato-bangalore-restaurants

**License:** [CHECK THE LICENSE ON THE KAGGLE PAGE AND WRITE IT HERE]

The dataset is not included in this repository. Download it from the link above (a free Kaggle account is needed) and save it as `data/raw/zomato.csv`.

**The data was changed in this project.** See "What the cleaning does".

## What the cleaning does
- The file has 51,717 rows, but the same restaurant appears several times. After removing repeats, 12,453 restaurants remain (39,264 repeated rows removed).
- Restaurants are identified by the part of the Zomato URL before the `?`.
- Ratings (like "3.9/5") and costs (like "1,200") were stored as text and are converted to numbers.
- 3,182 restaurants have no rating (26%) and 59 have no cost. These are left empty, not filled in.
- Missing location, restaurant type and cuisine are labelled "Unknown" and left out of the rankings.
- Cuisines and restaurant types hold several values in one cell, so they are saved in separate tables, one row per restaurant and value.

## Project structure
```
Data Analysis Application/
├── data/
│   ├── raw/                  # downloaded dataset (not in the repository)
│   └── processed/            # cleaned files created by the program
├── reports/
│   ├── charts/               # chart images
│   └── zomato_report.html    # final report
├── src/
│   ├── loader.py             # loads the raw file
│   ├── cleaner.py            # cleans the data and saves the cleaned files
│   ├── profiler.py           # checks the data before and after cleaning
│   ├── analyzer.py           # runs the analyses
│   ├── visualizer.py         # draws and saves the charts
│   └── reporter.py           # builds the HTML report
├── main.py                   # runs everything in order
├── requirements.txt
└── README.md
```

## How to run
1. Download the dataset and save it as `data/raw/zomato.csv`.
2. Create and activate a virtual environment:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```
3. Install the libraries:
   ```
   pip install -r requirements.txt
   ```
4. Run it from the project root:
   ```
   python main.py
   ```
5. Open `reports/zomato_report.html` in a browser.

The charts open in windows one at a time. Close each one to continue.

## Output files
- `data/processed/restaurant_clean.csv`: one row per restaurant
- `data/processed/restaurant_cuisines.csv`: one row per restaurant and cuisine
- `data/processed/restaurant_types.csv`: one row per restaurant and type
- `reports/charts/*.png`: the charts
- `reports/zomato_report.html`: the report

## Limits
- The data is one snapshot of Bangalore with no dates, so no trends over time can be shown.
- A quarter of restaurants have no rating and are left out of every rating result.
- Rankings by rating use only areas, cuisines and types with at least 50 ratings.
- The results show links between things, not causes.
- Brands are grouped by exact name, so a brand spelled two ways counts as two.
- Some chart titles describe the number of ratings, not the rating itself. Read each title and axis label.

## Tools
Python, pandas, matplotlib, seaborn, scipy