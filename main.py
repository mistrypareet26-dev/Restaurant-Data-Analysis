from pathlib import Path

from src.loader import load_data
from src import cleaner, profiler, analyzer, visualizer, reporter
from src.config import RAW_PATH



def main():
    raw = load_data(RAW_PATH)
    profiler.profile_data(raw, "raw")
    profiler.profile_categories(raw, "raw")

    df_cleaned = cleaner.clean_data(raw.copy())
    cuisines = cleaner.make_cuisines_table(df_cleaned)
    types = cleaner.make_types_table(df_cleaned)

    cleaner.save_clean_data(df_cleaned)
    cleaner.save_cuisines(cuisines)
    cleaner.save_types(types)

    profiler.profile_data(df_cleaned, "cleaned")
    profiler.profile_categories(df_cleaned, "cleaned")
    profiler.profile_numeric(df_cleaned)
    summary = profiler.compare_raw_clean(raw, df_cleaned)

    merged_data = analyzer.merge_cuisine_ratings(cuisines, df_cleaned)
    merged_types = types.merge(df_cleaned[["url_id", "rating"]], on="url_id", how="left")

    results = {
        "locations": analyzer.top_locations(df_cleaned),
        "area_ratings": analyzer.area_rating_table(df_cleaned),
        "online": analyzer.online_order_ratings(df_cleaned),
        "booking": analyzer.book_table_summary(df_cleaned),
        "corr": analyzer.cost_rating_correlation(df_cleaned),
        "cuisines": analyzer.top_cuisines(merged_data),
        "best_cuisines": analyzer.cuisine_rating_table(merged_data),
        "types": analyzer.top_types(types),
        "best_types": analyzer.type_rating_table(merged_types),
        "chains": analyzer.top_chains(df_cleaned),
    }

    visualizer.plot_top_locations(df_cleaned)
    visualizer.plot_best_rated_locations(df_cleaned)
    visualizer.plot_online_order(df_cleaned)
    visualizer.plot_cost_vs_rating(df_cleaned)
    visualizer.plot_top_cuisines(merged_data)
    visualizer.plot_restaurant_types(merged_types)
    visualizer.plot_top_brands(df_cleaned)

    reporter.build_report(results, summary)


if __name__ == "__main__":
    main()