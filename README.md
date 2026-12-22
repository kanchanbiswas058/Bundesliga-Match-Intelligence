# ⚽ Bundesliga Match Intelligence

An end-to-end football data analytics project focused on historical Bundesliga match analysis, team performance, goal trends, Elo ratings, and match outcome simulation.

## 🚀 Live Dashboard

[**Open Bundesliga Match Intelligence Dashboard**](https://bundesliga-match-intelligence-mtmxf3haowmumgvvqi66we.streamlit.app/)

## 📌 Project Overview

This project analyzes historical football match data from Bundesliga 1 and Bundesliga 2 to identify performance patterns, analyze goals, compare teams, and explore match outcome predictions.

The project combines Python, SQL, PostgreSQL, data analytics, statistical modeling, and Streamlit to create an interactive football analytics dashboard.

## 🎯 Project Objectives

- Analyze historical match results and team performance.
- Compare home and away team performance.
- Identify goal-scoring trends and patterns.
- Analyze goal timing and match outcomes.
- Calculate team Elo ratings.
- Explore match outcome predictions.
- Simulate possible match outcomes using Monte Carlo simulation.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas, NumPy | Data cleaning and manipulation |
| PostgreSQL | Database management and SQL analysis |
| SQL | Queries and analytical reporting |
| Scikit-learn / Statistical methods | Analytical modeling where applicable |
| Plotly | Interactive visualizations |
| Streamlit | Interactive dashboard |
| GitHub | Version control and project hosting |
| Streamlit Community Cloud | Dashboard deployment |

## 📊 Dataset Overview

- Leagues: Bundesliga 1 and Bundesliga 2
- Historical matches: 9,792
- Team records: 55
- Season start years: 2010–2025
- Match date range: August 2020? 

## 🔍 Key Analysis

### 1. Match Analysis
- Home wins, away wins, and draws.
- Match result distribution.
- Historical match patterns.

### 2. Team Performance
- Overall team performance.
- Home and away comparisons.
- Team rankings and performance indicators.

### 3. Goals Analysis
- Top goal scorers.
- Seasonal goal trends.
- Goal timing analysis.

### 4. Elo Ratings and Predictions
- Calculate team Elo ratings.
- Rank teams based on Elo scores.
- Estimate match outcome probabilities.
- Evaluate historical prediction performance.

### 5. Monte Carlo Simulation
- Run 10,000 simulations for a selected match scenario.
- Estimate possible home win, draw, and away win outcomes.

## 📈 Model Evaluation

The Elo-based historical backtest produced:

- Accuracy: 47.93%
- Log Loss: 1.2299

The backtest did not predict draws, which is an important limitation to consider when interpreting its accuracy.

## 📁 Project Structure

```text
Bundesliga-Match-Intelligence/
│
├── dashboard/
│   └── app.py
│
├── data/
│   └── processed/
│       ├── fact_match.csv
│       ├── dim_team.csv
│       ├── team_overall_performance.csv
│       ├── team_home_away_performance.csv
│       ├── top_goal_scorers.csv
│       ├── season_goal_trends.csv
│       ├── goal_timing_analysis.csv
│       ├── match_result_distribution.csv
│       ├── elo_team_ratings.csv
│       └── elo_match_predictions.csv
│
├── outputs/
│   └── monte_carlo_simulation.csv
│
└── requirements.txt
```

## 🌐 Deployment

The interactive dashboard is deployed using Streamlit Community Cloud.

**Live Application:**  
https://bundesliga-match-intelligence-mtmxf3haowmumgvvqi66we.streamlit.app/

## 💡 Key Learning Outcomes

- Working with structured football match datasets.
- Performing data cleaning and transformation using Python.
- Writing SQL queries for analytical insights.
- Managing data using PostgreSQL.
- Applying Elo rating calculations and Monte Carlo simulation.
- Creating interactive dashboards using Streamlit and Plotly.
- Deploying a data analytics application using GitHub.

## 👩‍💻 Author

**Kanchan Biswas**

[GitHub Repository](https://github.com/kanchanbiswas058/Bundesliga-Match-Intelligence)
