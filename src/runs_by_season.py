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
    matches[["id","season"]],
    left_on="match_id",
    right_on="id"
)

season_runs = (
    merged.groupby("season")
    ["batsman_runs"]
    .sum()
)

plt.figure(figsize=(12,6))

bars = plt.bar(
    season_runs.index,
    season_runs.values
)

plt.title(
    "Virat Kohli IPL Runs by Season"
)

plt.xlabel("Season")
plt.ylabel("Runs")

plt.xticks(rotation=45)

for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 10,
        str(int(height)),
        ha='center'
    )

plt.tight_layout()

plt.savefig(
    "visualizations/runs_by_season.png"
)

plt.show()
