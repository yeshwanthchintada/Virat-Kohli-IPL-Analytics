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
    matches[["id", "season"]],
    left_on="match_id",
    right_on="id"
)

season_runs = (
    merged.groupby("season")
    ["batsman_runs"]
    .sum()
)

season_balls = (
    merged.groupby("season")
    .size()
)

strike_rate = (
    season_runs /
    season_balls
) * 100

plt.figure(figsize=(12,6))

bars = plt.bar(
    strike_rate.index,
    strike_rate.values
)

plt.title(
    "Virat Kohli IPL Strike Rate by Season"
)

plt.xlabel("Season")
plt.ylabel("Strike Rate")

plt.xticks(rotation=45)

for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width()/2,
        height,
        f"{height:.1f}",
        ha="center"
    )

plt.tight_layout()

plt.savefig(
    "visualizations/strike_rate_by_season.png"
)

plt.show()
