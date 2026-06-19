import pandas as pd

deliveries = pd.read_csv(
    "data/archive (1)/deliveries.csv"
)

virat = deliveries[
    deliveries["batter"] == "V Kohli"
]

total_runs = virat["batsman_runs"].sum()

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

balls_faced = len(
    virat[
        virat["extras_type"] != "wides"
    ]
)

strike_rate = (
    total_runs /
    balls_faced
) * 100

print("="*40)
print("VIRAT KOHLI IPL CAREER STATS")
print("="*40)

print(f"Runs: {total_runs}")
print(f"Fours: {fours}")
print(f"Sixes: {sixes}")
print(f"Balls Faced: {balls_faced}")
print(f"Strike Rate: {strike_rate:.2f}")