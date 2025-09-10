
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="IPL Dashboard", layout="wide")

# ----------------------
# Custom CSS for Big Header
# ----------------------
st.markdown("""
    <style>
        .main-title {
            font-size:50px !important;
            font-weight:bold;
            text-align:center;
            padding:40px;
            background: linear-gradient(#000000);
            color: white;
            border-radius: 12px;
            margin-bottom: 30px;
        }
    </style>
""", unsafe_allow_html=True)

# ----------------------
# Big Header Section
# ----------------------
st.markdown('<div class="main-title">🏏 IPL Data Analysis Dashboard (2008 - 2024)</div>', unsafe_allow_html=True)

# ----------------------
# Load Data
# ----------------------
@st.cache_data
def load_data():
    matches = pd.read_csv("data/matches.csv")
    deliveries = pd.read_csv("data/deliveries.csv")
    return matches, deliveries

matches, deliveries = load_data()

# ----------------------
# Sidebar Menu
# ----------------------
st.sidebar.title("📊 Explore IPL Stats")
menu = st.sidebar.radio("Select Section", [
    "Overview",
    "Matches & Wins",
    "Toss Analysis",
    "Top Batsmen (Runs)",
    "Top Batsmen (Sixes & Fours)",
    "Batting Averages & Strike Rates",
    "Top Bowlers (Wickets)",
    "Bowling Economy & Strike Rates",
    "Dot Balls"
])

# ----------------------
# Sections
# ----------------------

# Overview
if menu == "Overview":
    st.header("📌 Dataset Overview")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Matches Data")
        st.write(matches.shape)
        st.dataframe(matches.head())
    with col2:
        st.subheader("Deliveries Data")
        st.write(deliveries.shape)
        st.dataframe(deliveries.head())

# Matches & Wins
elif menu == "Matches & Wins":
    st.header("📌 Matches Played & Wins")

    total_matches = matches['team1'].value_counts() + matches['team2'].value_counts()
    matches_won = matches['winner'].value_counts()
    win_percentage = (matches_won / total_matches) * 100

    # 🔹 Top 10 filter for pie chart
    top10_wins = matches_won.head(10)
    top10_win_percentage = win_percentage.loc[top10_wins.index]

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Matches Won by Teams")
        st.dataframe(matches_won)

        # Bar Chart (all teams)
        fig, ax = plt.subplots(figsize=(8,5))
        # sns.barplot(x=matches_won.index, y=matches_won.values, palette="Oranges_r", ax=ax) --   old version
        sns.barplot(x=matches_won.index, y=matches_won.values, hue=matches_won.index, 
            palette="Oranges_r", ax=ax, legend=False) #new version
        ax.set_title("Matches Won by Teams")
        ax.set_xlabel("Teams")          
        ax.set_ylabel("Matches Won")
        # ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right")  -- old version
        plt.xticks(rotation=45, ha="right") # new version
        st.pyplot(fig)
        
        # Pie Chart (only Top 10)
        fig, ax = plt.subplots(figsize=(6,6))
        ax.pie(top10_wins.values, labels=top10_wins.index, autopct='%1.1f%%', startangle=90)
        ax.set_title("Matches Won Distribution (Top 10)")
        st.pyplot(fig)

    with col2:
        st.subheader("Win Percentage")
        st.dataframe(win_percentage.round(2))

        # Bar Chart (all teams)
        fig, ax = plt.subplots(figsize=(8,5))
        # sns.barplot(x=win_percentage.index, y=win_percentage.values, palette="Blues_r", ax=ax) -- old version
        sns.barplot(x=win_percentage.index, y=win_percentage.values, hue=win_percentage.index,
            palette="Blues_r", ax=ax, legend=False) # new version
        ax.set_title("Win Percentage of Teams")
        ax.set_xlabel("Teams")           
        ax.set_ylabel("Win Percentage")
        # ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right") -- old version  
        plt.xticks(rotation=45, ha="right") # new version
        st.pyplot(fig)

        # Pie Chart (only Top 10)
        fig, ax = plt.subplots(figsize=(6,6))
        ax.pie(top10_win_percentage.values, labels=top10_win_percentage.index, autopct='%1.1f%%', startangle=90)
        ax.set_title("Win % Distribution (Top 10)")
        st.pyplot(fig)


# Toss Analysis
elif menu == "Toss Analysis":
    st.header("📌 Toss Impact")

    matches['toss_win_match_win'] = matches['toss_winner'] == matches['winner']
    toss_winner_wins = matches['toss_win_match_win'].sum()
    toss_loser_wins = len(matches) - toss_winner_wins

    st.write("Toss Winner also Won Match:", toss_winner_wins)
    st.write("Toss Loser Won Match:", toss_loser_wins)

    col1, col2 = st.columns(2)
    with col1:
        fig, ax = plt.subplots(figsize=(6,6))
        ax.pie([toss_winner_wins, toss_loser_wins],
               labels=["Toss Winner Won", "Toss Loser Won"],
               autopct='%1.1f%%', startangle=90,
               colors=['green','red'], wedgeprops={'edgecolor':'black'})
        ax.set_title("Toss Impact on Match Result")
        st.pyplot(fig)
    with col2:
        fig, ax = plt.subplots(figsize=(6,6))
        sns.barplot(x=["Toss Winner Won", "Toss Loser Won"], y=[toss_winner_wins, toss_loser_wins], palette="Set2", ax=ax)
        ax.set_title("Toss Impact (Bar Chart)")
        st.pyplot(fig)

# Top Batsmen (Runs)
elif menu == "Top Batsmen (Runs)":
    st.header("📌 Top 10 Run Scorers")

    batsman_runs = deliveries.groupby("batter")["batsman_runs"].sum().sort_values(ascending=False)
    top_10 = batsman_runs.head(10)
    st.dataframe(top_10)

    col1, col2 = st.columns(2)

    with col1:
        fig, ax = plt.subplots(figsize=(8,6))
        # sns.barplot(x=top_10.index, y=top_10.values, palette="crest", ax=ax) -- old version
        sns.barplot(x=top_10.index, y=top_10.values, hue=top_10.index,
            palette="crest", ax=ax, legend=False) # new version
        ax.set_title("Top 10 Run Scorers")
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right")
        ax.set_xlabel("Batters")     
        ax.set_ylabel("Runs Scored") 
        st.pyplot(fig)

    with col2:
        fig, ax = plt.subplots(figsize=(6,6))
        ax.pie(top_10.values, labels=top_10.index, autopct='%1.1f%%', startangle=140)
        ax.set_title("Run Share of Top 10")
        st.pyplot(fig)

# Top Batsmen (Sixes & Fours)
elif menu == "Top Batsmen (Sixes & Fours)":
    st.header("📌 Top Six & Four Hitters")

    sixes = deliveries[deliveries["batsman_runs"] == 6].groupby("batter").size().sort_values(ascending=False).head(10)
    fours = deliveries[deliveries["batsman_runs"] == 4].groupby("batter").size().sort_values(ascending=False).head(10)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Top Six Hitters")
        st.dataframe(sixes)
        fig, ax = plt.subplots()
        sns.barplot(x=sixes.index, y=sixes.values, palette="Reds_r", ax=ax)
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right")
        ax.set_xlabel("Batters")          # X-axis label
        ax.set_ylabel("Number of Sixes") 
        st.pyplot(fig)

        fig, ax = plt.subplots(figsize=(6,6))
        ax.pie(sixes.values, labels=sixes.index, autopct='%1.1f%%', startangle=140)
        ax.set_title("Sixes Distribution")
        st.pyplot(fig)

    with col2:
        st.subheader("Top Four Hitters")
        st.dataframe(fours)
        fig, ax = plt.subplots()
        sns.barplot(x=fours.index, y=fours.values, palette="Greens_r", ax=ax)
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right")
        ax.set_xlabel("Batters")          # X-axis label
        ax.set_ylabel("Number of Fours") 
        st.pyplot(fig)

        fig, ax = plt.subplots(figsize=(6,6))
        ax.pie(fours.values, labels=fours.index, autopct='%1.1f%%', startangle=140)
        ax.set_title("Fours Distribution")
        st.pyplot(fig)

# Batting Averages & Strike Rates
elif menu == "Batting Averages & Strike Rates":
    st.header("📌 Batting Averages & Strike Rates")

    total_runs = deliveries.groupby('batter')['batsman_runs'].sum()
    dismissals = deliveries[deliveries['player_dismissed'].notnull()].groupby('player_dismissed').size()
    batting_stats = pd.DataFrame({'runs': total_runs})
    batting_stats['dismissals'] = dismissals
    batting_stats['dismissals'] = batting_stats['dismissals'].fillna(0)
    batting_stats = batting_stats[batting_stats['dismissals'] > 0]
    batting_stats['batting_average'] = batting_stats['runs'] / batting_stats['dismissals']

    top_avg = batting_stats[batting_stats['runs'] >= 1000].sort_values('batting_average', ascending=False).head(10)

    balls_faced = deliveries[(deliveries['extras_type'] != 'wides')].groupby('batter').size()
    strike_data = pd.DataFrame({'runs': total_runs, 'balls_faced': balls_faced})
    strike_data = strike_data[strike_data['balls_faced'] >= 500]
    strike_data['strike_rate'] = (strike_data['runs'] / strike_data['balls_faced']) * 100
    top_sr = strike_data.sort_values('strike_rate', ascending=False).head(10)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Top 10 Batting Averages")
        st.dataframe(top_avg)
        fig, ax = plt.subplots()
        sns.barplot(x=top_avg.index, y=top_avg['batting_average'], palette="Blues", ax=ax)
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right")
        st.pyplot(fig)

        fig, ax = plt.subplots(figsize=(6,6))
        ax.pie(top_avg['batting_average'], labels=top_avg.index, autopct='%1.1f%%', startangle=140)
        ax.set_title("Batting Average Distribution")
        st.pyplot(fig)

    with col2:
        st.subheader("Top 10 Strike Rates")
        st.dataframe(top_sr)
        fig, ax = plt.subplots()
        sns.barplot(x=top_sr.index, y=top_sr['strike_rate'], palette="Oranges", ax=ax)
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right")
        st.pyplot(fig)

        fig, ax = plt.subplots(figsize=(6,6))
        ax.pie(top_sr['strike_rate'], labels=top_sr.index, autopct='%1.1f%%', startangle=140)
        ax.set_title("Strike Rate Distribution")
        st.pyplot(fig)

# Top Bowlers (Wickets)
elif menu == "Top Bowlers (Wickets)":
    st.header("📌 Top 10 Wicket Takers")

    bowler_wickets = deliveries[deliveries["dismissal_kind"].notna()]
    bowler_wickets = bowler_wickets[bowler_wickets["dismissal_kind"] != "run out"]
    wickets = bowler_wickets.groupby("bowler")["is_wicket"].sum().sort_values(ascending=False).head(10)

    st.dataframe(wickets)
    col1, col2 = st.columns(2)
    with col1:
        fig, ax = plt.subplots()
        sns.barplot(x=wickets.index, y=wickets.values, palette="mako", ax=ax)
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right")
        ax.set_ylabel("Wickets Taken")
        st.pyplot(fig)
    with col2:
        fig, ax = plt.subplots(figsize=(6,6))
        ax.pie(wickets.values, labels=wickets.index, autopct='%1.1f%%', startangle=90)
        st.pyplot(fig)

# Bowling Economy & Strike Rates
elif menu == "Bowling Economy & Strike Rates":
    st.header("📌 Bowling Economy & Strike Rates")

    runs_conceded = deliveries.groupby('bowler')['total_runs'].sum()
    balls_bowled = deliveries.groupby('bowler').size()
    bowlers = pd.DataFrame({'runs': runs_conceded, 'balls': balls_bowled})
    bowlers = bowlers[bowlers['balls'] >= 500]
    bowlers['economy_rate'] = bowlers['runs'] / (bowlers['balls'] / 6)
    top_economy = bowlers.sort_values('economy_rate').head(10)

    wickets = deliveries[(deliveries['is_wicket'] == 1) & (deliveries['dismissal_kind'] != 'run out')].groupby('bowler').size()
    bowling_stats = pd.DataFrame({'wickets': wickets, 'balls_bowled': balls_bowled})
    bowling_stats = bowling_stats[bowling_stats['balls_bowled'] >= 500]
    bowling_stats['strike_rate'] = bowling_stats['balls_bowled'] / bowling_stats['wickets']
    top_sr = bowling_stats.sort_values('strike_rate').head(10)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Top 10 Economy Rates")
        st.dataframe(top_economy)
        fig, ax = plt.subplots()
        sns.barplot(x=top_economy.index, y=top_economy['economy_rate'], palette="Purples", ax=ax)
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right")
        st.pyplot(fig)

        fig, ax = plt.subplots(figsize=(6,6))
        ax.pie(top_economy['economy_rate'], labels=top_economy.index, autopct='%1.1f%%', startangle=140)
        ax.set_title("Economy Rate Distribution")
        st.pyplot(fig)

    with col2:
        st.subheader("Top 10 Bowling Strike Rates")
        st.dataframe(top_sr)
        fig, ax = plt.subplots()
        sns.barplot(x=top_sr.index, y=top_sr['strike_rate'], palette="Greens", ax=ax)
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right")
        st.pyplot(fig)

        fig, ax = plt.subplots(figsize=(6,6))
        ax.pie(top_sr['strike_rate'], labels=top_sr.index, autopct='%1.1f%%', startangle=140)
        ax.set_title("Bowling Strike Rate Distribution")
        st.pyplot(fig)

# Dot Balls
elif menu == "Dot Balls":
    st.header("📌 Top 10 Dot Ball Bowlers")

    dot_balls = deliveries[deliveries['total_runs'] == 0].groupby('bowler').size().sort_values(ascending=False).head(10)
    st.dataframe(dot_balls)

    col1, col2 = st.columns(2)
    with col1:
        fig, ax = plt.subplots()
        sns.barplot(x=dot_balls.index, y=dot_balls.values, palette="rocket", ax=ax)
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right")
        ax.set_title("Top 10 Dot Ball Bowlers")
        ax.set_xlabel("Bowlers")          # X-axis label
        ax.set_ylabel("Dot Balls") 
        st.pyplot(fig)

    with col2:
        fig, ax = plt.subplots(figsize=(6,6))
        ax.pie(dot_balls.values, labels=dot_balls.index, autopct='%1.1f%%', startangle=90)
        ax.set_title("Dot Balls Distribution")
        st.pyplot(fig)
