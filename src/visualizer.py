import matplotlib.pyplot as plt
import seaborn as sns
from src.config import CHARTS_DIR

CHARTS_PATH = CHARTS_DIR
CHARTS_PATH.mkdir(parents=True, exist_ok=True)


def plot_top_locations(df_cleaned):
    df_cleaned["location"].value_counts().head(10).plot(kind='barh', colormap='summer')
    plt.title('Top 10 Locations by number of restaurants')
    plt.xlabel('Number of restaurants')
    plt.ylabel('Locactions(areas)')
    plt.savefig(CHARTS_PATH + r"\top_locations.png", dpi=150, bbox_inches="tight")
    plt.show()
    plt.close()


def plot_best_rated_locations(df_cleaned):
    area_ratings = df_cleaned.groupby("location").agg(
        num_ratings=("rating", "count")
    )
    area_ratings = area_ratings[area_ratings["num_ratings"] >= 50]
    area_ratings.sort_values(["num_ratings"], ascending=False).head(10).plot(kind='barh', colormap='autumn')
    plt.title('Most rated Locations')
    plt.xlabel('Number of ratings')
    plt.ylabel('Locations')
    plt.savefig(CHARTS_PATH + r"\Most_rated_locations.png", dpi=150, bbox_inches="tight")
    plt.show()
    plt.close()


def plot_online_order(df_cleaned):
    online = df_cleaned.groupby("online_order").agg(
        num_rating=("rating", "count")
    )
    ax = online["num_rating"].plot(kind="bar", color='teal', rot=0)
    ax.set_title("Number of rated restaurants, with and without online ordering")
    ax.set_xlabel("Accepts online orders")
    ax.set_ylabel("Number of rated restaurants")
    plt.savefig(CHARTS_PATH + r"\online_order.png", dpi=150, bbox_inches="tight")
    plt.show()
    plt.close()


def plot_cost_vs_rating(df_cleaned):
    sns.scatterplot(data=df_cleaned, x='cost_for_two', y='rating')
    plt.title('Cost vs Rating')
    plt.savefig(CHARTS_PATH + r"\cost_vs_rating.png", dpi=150, bbox_inches="tight")
    plt.show()
    plt.close()


def plot_top_cuisines(merged_data):
    merged_data['cuisine'].value_counts().nlargest(10).plot(kind='barh', colormap='cool')
    plt.xlabel('Cuisines')
    plt.ylabel('Count')
    plt.savefig(CHARTS_PATH + r"\top_cuisines.png", dpi=150, bbox_inches="tight")
    plt.show()
    plt.close()


def plot_restaurant_types(merged_types):
    type_ratings = merged_types.groupby("type").agg(
        num_ratings=("rating", "count")
    )
    type_ratings = type_ratings[type_ratings["num_ratings"] >= 50]
    type_ratings.sort_values(
        ["num_ratings"], ascending=False
    ).head(10).plot(kind='barh', colormap='viridis')
    plt.xlabel('Number of ratings')
    plt.ylabel('Restaurant Type')
    plt.savefig(CHARTS_PATH + r"\restaurant_types.png", dpi=150, bbox_inches="tight")
    plt.show()
    plt.close()

def plot_top_brands(df_cleaned):
    df_cleaned.groupby('name').agg(
        num_url=('url_id', 'count')
    ).sort_values('num_url', ascending=False).head(10).plot(kind='barh', color='lime')
    plt.title('Top 10 restaurant brands by number of outlets')
    plt.xlabel('Number of outlets')
    plt.ylabel('Restaurant brand')
    plt.savefig(CHARTS_PATH + r"\top_brands.png", dpi=150, bbox_inches="tight")
    plt.show()
    plt.close()