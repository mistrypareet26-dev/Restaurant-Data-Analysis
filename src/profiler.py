import pandas as pd


def profile_data(df, label):
    print(f" Profile: {label} :-")
    print("Shape (rows, columns):", df.shape)
    print("Columns:", df.columns.tolist())
    df.info()
    missing_count = df.isna().sum()
    missing_percent = (df.isna().mean() * 100).round(1)
    print("Missing values (count):")
    print(missing_count)
    print("Missing values (percent):")
    print(missing_percent)
    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "missing_count": missing_count,
        "missing_percent": missing_percent,
    }


def profile_categories(df, label):
    print(f" Categories: {label} :-")
    unique_counts = df[["name", "location", "rest_type", "cuisines"]].nunique()
    online_counts = df["online_order"].value_counts()
    booking_counts = df["book_table"].value_counts()
    print("Number of unique values:")
    print(unique_counts)
    print("Online order:")
    print(online_counts)
    print("Table booking:")
    print(booking_counts)
    return {
        "unique_counts": unique_counts,
        "online_counts": online_counts,
        "booking_counts": booking_counts,
    }


def profile_numeric(df_cleaned):
    print(" Numeric summary (cleaned data) :-")
    summary = df_cleaned[["votes", "cost_for_two", "rating"]].describe()
    zero_votes = int((df_cleaned["votes"] == 0).sum())
    rating_in_range = bool(df_cleaned["rating"].dropna().between(0, 5).all())
    print(summary)
    print("Restaurants with zero votes:", zero_votes)
    print("All ratings between 0 and 5:", rating_in_range)
    return {
        "summary": summary,
        "zero_votes": zero_votes,
        "rating_in_range": rating_in_range,
    }


def compare_raw_clean(raw, df_cleaned):
    repeated_removed = raw.shape[0] - df_cleaned.shape[0]
    print(" Raw vs cleaned :-")
    print("Raw rows:", raw.shape[0])
    print("Restaurants after cleaning:", df_cleaned.shape[0])
    print("Repeated rows removed:", repeated_removed)
    print("Missing ratings:", int(df_cleaned["rating"].isna().sum()))
    print("Missing costs:", int(df_cleaned["cost_for_two"].isna().sum()))
    return {
        "raw_rows": raw.shape[0],
        "restaurants": df_cleaned.shape[0],
        "repeated_removed": repeated_removed,
        "missing_ratings": int(df_cleaned["rating"].isna().sum()),
        "missing_costs": int(df_cleaned["cost_for_two"].isna().sum()),
    }