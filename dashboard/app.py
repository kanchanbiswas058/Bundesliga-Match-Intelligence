
import os
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(
    page_title="Bundesliga Match Intelligence",
    page_icon="⚽",
    layout="wide"
)

BASE_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_PATH, "data", "processed")
OUTPUT_PATH = os.path.join(BASE_PATH, "outputs")

@st.cache_data
def load_data(filename, folder=DATA_PATH):
    path = os.path.join(folder, filename)
    if os.path.exists(path):
        return pd.read_csv(path)
    return pd.DataFrame()

def find_col(df, candidates):
    lookup = {c.lower(): c for c in df.columns}
    for candidate in candidates:
        if candidate.lower() in lookup:
            return lookup[candidate.lower()]
    return None

def show_table(df):
    if not df.empty:
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No data available.")

def show_chart(df, title):
    if df.empty:
        st.info("No data available for this chart.")
        return

    numeric = df.select_dtypes(include="number").columns.tolist()
    if not numeric:
        st.info("No numeric data available for a chart.")
        return

    x_col = df.columns[0]
    y_col = numeric[0]

    if x_col == y_col and len(df.columns) > 1:
        x_col = df.columns[1]

    fig = px.bar(df, x=x_col, y=y_col, title=title)
    st.plotly_chart(fig, use_container_width=True)

matches = load_data("fact_match.csv")
teams = load_data("dim_team.csv")
overall = load_data("team_overall_performance.csv")
home_away = load_data("team_home_away_performance.csv")
scorers = load_data("top_goal_scorers.csv")
trends = load_data("season_goal_trends.csv")
timing = load_data("goal_timing_analysis.csv")
results = load_data("match_result_distribution.csv")
elo = load_data("elo_team_ratings.csv")
predictions = load_data("elo_match_predictions.csv")
monte_carlo = load_data("monte_carlo_simulation.csv", OUTPUT_PATH)

st.title("⚽ Bundesliga Match Intelligence")
st.caption("Historical Match Analysis | Team Performance | Elo Ratings | Match Predictions")

page = st.sidebar.radio(
    "Dashboard Sections",
    [
        "Overview",
        "Team Analysis",
        "Goals Analysis",
        "Match Analysis",
        "Elo & Predictions",
        "Monte Carlo Simulation"
    ]
)

if page == "Overview":
    st.header("League Overview")

    total_matches = len(matches)
    home_col = find_col(matches, ["home_goals_ft"])
    away_col = find_col(matches, ["away_goals_ft"])
    season_col = find_col(matches, ["season_start_year"])

    total_goals = 0
    if home_col and away_col:
        total_goals = (
            pd.to_numeric(matches[home_col], errors="coerce").fillna(0).sum()
            + pd.to_numeric(matches[away_col], errors="coerce").fillna(0).sum()
        )

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Matches", f"{total_matches:,}")
    c2.metric("Total Teams", f"{len(teams):,}")
    c3.metric("Total Goals", f"{int(total_goals):,}")
    c4.metric(
        "Seasons Covered",
        matches[season_col].nunique() if season_col else "N/A"
    )

    st.subheader("Match Result Distribution")
    show_chart(results, "Match Results")
    st.subheader("Season Goal Trends")
    show_chart(trends, "Goals Across Seasons")

elif page == "Team Analysis":
    st.header("Team Performance Analysis")

    st.subheader("Overall Team Performance")
    show_chart(overall, "Team Performance")
    show_table(overall)

    st.subheader("Home vs Away Performance")
    show_chart(home_away, "Home and Away Performance")
    show_table(home_away)

    st.subheader("Elo Team Rankings")
    show_chart(elo, "Team Elo Ratings")
    show_table(elo)

elif page == "Goals Analysis":
    st.header("Goal Analysis")

    st.subheader("Top Goal Scorers")
    show_chart(scorers, "Top Goal Scorers")
    show_table(scorers)

    st.subheader("Season Goal Trends")
    show_chart(trends, "Season Goal Trends")
    show_table(trends)

    st.subheader("Goal Timing Analysis")
    show_chart(timing, "Goal Timing")
    show_table(timing)

elif page == "Match Analysis":
    st.header("Match Analysis")

    st.subheader("Match Result Distribution")
    show_chart(results, "Home Wins, Away Wins and Draws")
    show_table(results)

    st.subheader("Historical Match Data")
    show_table(matches.head(100))

elif page == "Elo & Predictions":
    st.header("Elo Ratings and Match Predictions")

    st.subheader("Team Elo Rankings")
    show_chart(elo, "Elo Ratings")
    show_table(elo)

    st.subheader("Match Predictions")
    show_table(predictions)

elif page == "Monte Carlo Simulation":
    st.header("Monte Carlo Match Simulation")
    st.caption("Simulation results based on 10,000 runs.")

    show_table(monte_carlo)

    if not monte_carlo.empty:
        show_chart(monte_carlo, "Monte Carlo Simulation Results")
