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

opponent_runs = (
    virat.groupby("bowling_team")
    ["batsman_runs"]
    .sum()
    .sort_values(ascending=False)
)

print(opponent_runs)

plt.figure(figsize=(12,6))

bars = plt.bar(
    opponent_runs.index,
    opponent_runs.values
)

plt.title(
    "Virat Kohli Runs Against IPL Teams"
)

plt.xlabel("Opponent Team")
plt.ylabel("Runs")

plt.xticks(rotation=45)

for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width()/2,
        height,
        str(int(height)),
        ha="center"
    )

plt.tight_layout()

plt.savefig(
    "visualizations/opponent_analysis.png"
)

plt.show()
