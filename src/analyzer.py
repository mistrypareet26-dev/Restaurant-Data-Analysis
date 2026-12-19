import pandas as pd

def top_locations(df_cleaned):
    result = df_cleaned["location"].value_counts().head(10)
    print("Top 10 locations by number of restaurants:")
    print(result)
    return result


def area_rating_table(df_cleaned):
    area_ratings = df_cleaned.groupby("location").agg(
        median_rating=("rating", "median"),
        mean_rating=("rating", "mean"),
        num_ratings=("rating", "count")
    )
    area_ratings = area_ratings[area_ratings["num_ratings"] >= 50]
    result = area_ratings.sort_values(["median_rating", "mean_rating", "num_ratings"], ascending=False).head(10)
    print("Top 10 best-rated locations (areas with at least 50 ratings):")
    print(result)
    return result


def online_order_ratings(df_cleaned):
    result = df_cleaned.groupby('online_order').agg(
        mean_rating=("rating", "mean"),
        median_rating=("rating", "median"),
        num_ratings=("rating", "count")
    )
    print("Ratings for restaurants with and without online ordering:")
    print(result)
    return result


def book_table_summary(df_cleaned):
    result = df_cleaned.groupby('book_table').agg(
        mean_rating=("rating", "mean"),
        median_rating=("rating", "median"),
        mean_cost=("cost_for_two", "mean"),
        median_cost=("cost_for_two", "median"),
    ).sort_values(['mean_rating', 'median_rating', 'mean_cost', 'median_cost'], ascending=False)
    print("Rating and cost for two, with and without table booking:")
    print(result)
    return result


def cost_rating_correlation(df_cleaned):
    result = df_cleaned['cost_for_two'].corr(df_cleaned['rating'], method='spearman')
    print("Spearman correlation between cost for two and rating:")
    print(result)
    return result


def merge_cuisine_ratings(cuisines, df_cleaned):
    merged_data = cuisines.merge(df_cleaned[["url_id", "rating"]], on="url_id", how="left")
    return merged_data


def cuisine_rating_table(merged_data):
    cuisine_ratings = merged_data.groupby("cuisine").agg(
        median_rating=("rating", "median"),
        mean_rating=("rating", "mean"),
        num_ratings=("rating", "count")
    )
    cuisine_ratings = cuisine_ratings[cuisine_ratings["num_ratings"] >= 50]
    result = cuisine_ratings.sort_values(
        ["median_rating", "mean_rating", "num_ratings"], ascending=False
    ).head(10)
    print("Top 10 best-rated cuisines (cuisines with at least 50 ratings):")
    print(result)
    return result


def top_cuisines(merged_data):
    result = merged_data['cuisine'].value_counts().nlargest(10)
    print("Top 10 most common cuisines (number of restaurants):")
    print(result)
    return result


def top_types(types):
    result = types["type"].value_counts().head(10)
    print("Top 10 most common restaurant types (number of restaurants):")
    print(result)
    return result


def type_rating_table(merged_types):
    type_ratings = merged_types.groupby("type").agg(
        median_rating=("rating", "median"),
        mean_rating=("rating", "mean"),
        num_ratings=("rating", "count")
    )
    type_ratings = type_ratings[type_ratings["num_ratings"] >= 50]
    result = type_ratings.sort_values(
        ["median_rating", "mean_rating", "num_ratings"], ascending=False
    ).head(10)
    print("Top 10 best-rated restaurant types (types with at least 50 ratings):")
    print(result)
    return result


def top_chains(df_cleaned):
    result = df_cleaned.groupby('name').agg(
        num_url=('url_id', 'count')
    ).sort_values('num_url', ascending=False).head(10)
    print("Top 10 restaurant names with the most outlets:")
    print(result)
    return result