import streamlit as st
import pandas as pd

# ---------------------
# Page Config
# ---------------------
st.set_page_config(
    page_title="Virat Kohli IPL Analytics",
    page_icon="🏏",
    layout="wide"
)

# ---------------------
# Load Data
# ---------------------
deliveries = pd.read_csv(
    "data/archive (1)/deliveries.csv"
)

virat = deliveries[
    deliveries["batter"] == "V Kohli"
]

# ---------------------
# Career Stats
# ---------------------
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

# ---------------------
# Sidebar
# ---------------------
page = st.sidebar.radio(
    "Select Analysis",
    [
        "Career Overview",
        "Runs by Season",
        "Strike Rate Analysis",
        "Opponent Analysis",
        "Venue Analysis",
        "Boundary Analysis"
    ]
)

# ---------------------
# Career Overview
# ---------------------
if page == "Career Overview":

    st.title("🏏 Virat Kohli IPL Analytics Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Runs",
        total_runs
    )

    col2.metric(
        "Strike Rate",
        round(strike_rate, 2)
    )

    col3.metric(
        "Fours",
        fours
    )

    col4.metric(
        "Sixes",
        sixes
    )

    st.markdown("---")

    st.write("""
    Virat Kohli IPL career analytics dashboard
    built using real ball-by-ball IPL data.
    """)

# ---------------------
# Other Pages
# ---------------------
elif page == "Runs by Season":

    st.title("📈 Runs by Season")

    matches = pd.read_csv(
        "data/archive (1)/matches.csv"
    )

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

    st.bar_chart(season_runs)
    
    st.dataframe(
        season_runs.reset_index()
    )
    
elif page == "Strike Rate Analysis":

    st.title("⚡ Strike Rate Analysis")

    matches = pd.read_csv(
        "data/archive (1)/matches.csv"
    )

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

    st.line_chart(strike_rate)

    st.dataframe(
        strike_rate
        .reset_index()
        .rename(
            columns={
                0: "Strike Rate"
            }
        )
    )
    
elif page == "Opponent Analysis":

    st.title("🎯 Opponent Analysis")

    opponent_runs = (
        virat.groupby("bowling_team")
        ["batsman_runs"]
        .sum()
        .sort_values(
            ascending=False
        )
    )

    st.bar_chart(
        opponent_runs
    )

    st.dataframe(
        opponent_runs
        .reset_index()
    )
    
elif page == "Venue Analysis":

    st.title("🏟️ Venue Analysis")

    matches = pd.read_csv(
        "data/archive (1)/matches.csv"
    )

    merged = virat.merge(
        matches[["id", "venue"]],
        left_on="match_id",
        right_on="id"
    )

    venue_runs = (
        merged.groupby("venue")
        ["batsman_runs"]
        .sum()
        .sort_values(
            ascending=False
        )
        .head(10)
    )

    st.bar_chart(
        venue_runs
    )

    st.dataframe(
        venue_runs
        .reset_index()
    )
    
elif page == "Boundary Analysis":

    st.title("🚀 Boundary Analysis")

    # Total Runs
    total_runs = virat["batsman_runs"].sum()

    # Count Fours and Sixes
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

    # Runs from Boundaries
    boundary_runs = (
        fours * 4 +
        sixes * 6
    )

    boundary_percentage = (
        boundary_runs / total_runs
    ) * 100

    # Metrics
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Boundary Runs",
        boundary_runs
    )

    col2.metric(
        "Fours",
        fours
    )

    col3.metric(
        "Sixes",
        sixes
    )

    st.markdown("---")

    st.metric(
        "Boundary Dependency %",
        f"{boundary_percentage:.2f}%"
    )

    # Pie Chart Data
    chart_data = pd.DataFrame({
        "Category": [
            "Boundary Runs",
            "Other Runs"
        ],
        "Runs": [
            boundary_runs,
            total_runs - boundary_runs
        ]
    })

    st.subheader(
        "Boundary Contribution"
    )

    st.bar_chart(
        chart_data.set_index(
            "Category"
        )
    )

    st.dataframe(
        chart_data
    )
    