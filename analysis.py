import pandas as pd
import matplotlib.pyplot as plt

matches = pd.read_csv("data/archive (1)/matches.csv")
deliveries = pd.read_csv("data/archive (1)/deliveries.csv")

virat = deliveries[
    deliveries["batter"] == "V Kohli"
]

merged = virat.merge(
    matches[["id", "season"]],
    left_on="match_id",
    right_on="id"
)

season_runs = (
    merged
    .groupby("season")["batsman_runs"]
    .sum()
)

plt.figure(figsize=(12,6))

season_runs.plot(
    kind="bar"
)

plt.title(
    "Virat Kohli IPL Runs by Season"
)

plt.xlabel("Season")
plt.ylabel("Runs")

plt.tight_layout()

plt.show()