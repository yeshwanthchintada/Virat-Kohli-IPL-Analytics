import pandas as pd
import matplotlib.pyplot as plt

deliveries = pd.read_csv(
    "data/archive (1)/deliveries.csv"
)

virat = deliveries[
    deliveries["batter"] == "V Kohli"
]

# Total runs
total_runs = virat["batsman_runs"].sum()

# Count fours and sixes
fours = len(
    virat[
        virat["batsman_runs"] == 4
    ]
)

sixes = len(
    virat[
        virat["batsman_runs"] == 6
    ]
)

# Runs from boundaries
boundary_runs = (
    fours * 4 +
    sixes * 6
)

boundary_percentage = (
    boundary_runs /
    total_runs
) * 100

print("="*40)
print("BOUNDARY ANALYSIS")
print("="*40)

print(f"Total Runs: {total_runs}")
print(f"Fours: {fours}")
print(f"Sixes: {sixes}")
print(f"Boundary Runs: {boundary_runs}")
print(f"Boundary %: {boundary_percentage:.2f}")

# Pie Chart
labels = [
    "Boundary Runs",
    "Other Runs"
]

sizes = [
    boundary_runs,
    total_runs - boundary_runs
]

plt.figure(figsize=(7,7))

plt.pie(
    sizes,
    labels=labels,
    autopct="%1.1f%%"
)

plt.title(
    "Virat Kohli Boundary Dependency"
)

plt.savefig(
    "visualizations/boundary_analysis.png"
)

plt.show()
