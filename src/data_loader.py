import pandas as pd

def load_data():
    matches = pd.read_csv(
        "data/archive (1)/matches.csv"
    )

    deliveries = pd.read_csv(
        "data/archive (1)/deliveries.csv"
    )

    return matches, deliveries
