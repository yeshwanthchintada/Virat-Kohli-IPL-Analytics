import pandas as pd
import matplotlib.pyplot as plt

matches = pd.read_csv(
    "data/archive (1)/matches.csv"
)

deliveries = pd.read_csv(
    "data/archive (1)/deliveries.csv"
)

virat = deliveries[
    deliveries["batter"] == "V Kohli"
]

merged = virat.merge(
    matches[["id","venue"]],
    left_on="match_id",
    right_on="id"
)

venue_runs = (
    merged.groupby("venue")
    ["batsman_runs"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(venue_runs)

plt.figure(figsize=(12,6))

plt.bar(
    venue_runs.index,
    venue_runs.values
)

plt.title(
    "Top Venues for Virat Kohli"
)

plt.xticks(rotation=60)

plt.tight_layout()

plt.savefig(
    "visualizations/venue_analysis.png"
)

plt.show()
