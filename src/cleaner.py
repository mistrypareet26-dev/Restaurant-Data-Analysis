import pandas as pd
from src.config import PROCESSED_DIR




def create_url_id(df):
    df["url_cleaned"] = df["url"].str.split("?").str[0].str.split("/").str[3::].str.join("-")
    return df


def remove_duplicates(df):
    df = df.drop_duplicates(subset="url_cleaned").copy()
    return df


def clean_rating(df):
    df["rate_cleaned"] = df["rate"].str.split("/").str[0].str.strip()
    df["rate_cleaned"] = pd.to_numeric(df["rate_cleaned"], errors="coerce")
    return df


def clean_cost(df):
    df = df.rename(columns={"approx_cost(for two people)": "cost"})
    df["cost"] = df["cost"].str.replace(",", "")
    df["cost"] = pd.to_numeric(df["cost"], errors="coerce")
    return df


def drop_columns(df):
    df = df.drop(columns={"url", "address", "dish_liked", "rate", "phone", "reviews_list",
                          "menu_item", "listed_in(type)", "listed_in(city)"})
    return df


def rename_columns(df):
    df = df.rename(columns={"rate_cleaned": "rating",
                            "cost": "cost_for_two",
                            "url_cleaned": "url_id"})
    return df


def fill_missing(df):
    for col in ["location", "rest_type", "cuisines"]:
        df[col] = df[col].fillna("Unknown")
    return df


def clean_data(df):
    df = create_url_id(df)
    df = remove_duplicates(df)
    df = clean_rating(df)
    df = clean_cost(df)
    df = drop_columns(df)
    df = rename_columns(df)
    df = fill_missing(df)
    return df


def make_cuisines_table(df_cleaned):
    cuisines = df_cleaned[["url_id", "cuisines"]].copy()
    cuisines["cuisine"] = cuisines["cuisines"].str.split(",")
    cuisines = cuisines.explode("cuisine")
    cuisines["cuisine"] = cuisines["cuisine"].str.strip()
    cuisines = cuisines[cuisines["cuisine"] != "Unknown"]
    cuisines = cuisines[["url_id", "cuisine"]].drop_duplicates()
    return cuisines


def make_types_table(df_cleaned):
    types = df_cleaned[["url_id", "rest_type"]].copy()
    types["type"] = types["rest_type"].str.split(",")
    types = types.explode("type")
    types["type"] = types["type"].str.strip()
    types = types[types["type"] != "Unknown"]
    types = types[["url_id", "type"]].drop_duplicates()
    return types


def save_clean_data(df):
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_DIR / "restaurant_clean.csv", index=False)


def save_cuisines(cuisines):
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    cuisines.to_csv(PROCESSED_DIR / "restaurant_cuisines.csv", index=False)


def save_types(types):
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    types.to_csv(PROCESSED_DIR / "restaurant_types.csv", index=False)