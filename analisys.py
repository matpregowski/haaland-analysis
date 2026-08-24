import pandas as pd
import sqlite3 
import matplotlib.pyplot as plt

def load_data():
    matches_df = pd.read_csv("data/matches.csv")
    haaland_df = pd.read_csv("data/haaland.csv", header=1)

    haaland_df = haaland_df.dropna(subset=['Date'])

    analysis_df = pd.merge(haaland_df, matches_df, on="Date")

    analysis_df = analysis_df.rename(columns={
        "Opponent_x": "opponent",
        "Venue_x": "venue",
        "Result_x": "result"
    })

    return analysis_df

def test_data(analysis_df):
    assert len(analysis_df) == 31
    assert analysis_df["Gls"].notna().all()
    assert analysis_df["GF"].notna().all()
    assert analysis_df["GA"].notna().all()

top6 = ["Liverpool", "Arsenal", "Chelsea", "Newcastle", "Aston Villa"]
bottom6 = ["Manchester Utd", "Wolves", "Tottenham", "Leicester City", "Ipswich Town", "Southampton"]

def classify_opponent(opponent):
    if opponent in top6:
        return "Top 6"
    elif opponent in bottom6:
        return "Bottom 6"
    else:
        return "Middle"

def create_bar_chart(x, y, title, xlabel, ylabel, filename):
    bars = plt.bar(x, y)
    plt.bar_label(bars)

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)

    plt.savefig(
        f"charts/{filename}",
        bbox_inches="tight",
        dpi=300
    )

    plt.close()


def main():
    analysis_df = load_data()
    test_data(analysis_df)

    analysis_df["opponent_group"] = analysis_df["opponent"].apply(classify_opponent)
    analysis_df["haaland_scored"] = analysis_df["Gls"] > 0

    conn = sqlite3.connect("haaland_analysis.db")

    analysis_df.to_sql("haaland_stats", conn, if_exists="replace")


    query1 = """
    SELECT
        haaland_scored,
        COUNT(*) AS number_matches,
        SUM(GF) AS city_goals,
        ROUND(AVG(GF), 2) AS city_goals_per_match,
        SUM(CASE
            WHEN result LIKE 'W%' THEN 3
            WHEN result LIKE 'D%' THEN 1
            WHEN result LIKE 'L%' THEN 0
            ELSE 0
        END) AS total_points,
        ROUND(
            100.0 * SUM(
                CASE
                    WHEN result LIKE 'W%' THEN 1
                    ELSE 0
                END
            ) / COUNT(*),
            2
        ) AS win_rate,
        ROUND(
            AVG(
                CASE
                    WHEN result LIKE 'W%' THEN 3
                    WHEN result LIKE 'D%' THEN 1
                    WHEN result like 'L%' THEN 0
                    ELSE 0
                END
            ), 2
        ) AS points_per_match,
        ROUND(AVG(GF - GA), 2) AS goal_diff_per_match,
        SUM(CASE
                WHEN result LIKE 'W%' THEN 1
                ELSE 0
            END) as wins,
        SUM(CASE
                WHEN result LIKE 'D%' THEN 1
                ELSE 0
            END) as draws,
        SUM(CASE
                WHEN result LIKE 'L%' THEN 1
                ELSE 0
            END) as losses
    FROM haaland_stats
    GROUP BY haaland_scored
    """

    performance_analysis = pd.read_sql_query(query1, conn)
    performance_analysis["haaland_scored"] = performance_analysis["haaland_scored"].map({
        0: "Didn't score",
        1: "Scored"
    })

    print(performance_analysis.to_string(index=False))

    query2 = """
    SELECT  
        opponent,
        Sum(Gls) AS total_goals
    FROM haaland_stats 
    GROUP BY opponent
    ORDER BY total_goals DESC
    LIMIT 3

    """

    top_opponents = pd.read_sql_query(query2, conn)
    print(top_opponents.to_string(index=False))

    query3 = """
    SELECT
        venue AS location,
        Count(*) AS matches,
        Sum(Gls) AS total_goals,
        Round(AVG(Gls), 2) AS goals_per_match
    FROM haaland_stats
    GROUP BY venue
    ORDER BY total_goals



    """

    home_away_analysis = pd.read_sql_query(query3, conn)
    print(home_away_analysis.to_string(index=False))


    query4 = """
    SELECT
        opponent_group,
        COUNT(*) as matches,
        ROUND(AVG(Gls), 2) AS haaland_goals_per_match,
        ROUND(AVG(GF), 2) AS city_goals_per_match,
        SUM(Gls) AS haaland_goals
        
    FROM haaland_stats
    GROUP BY opponent_group


    """


    opponent_analysis = pd.read_sql_query(query4, conn)
    print(opponent_analysis.to_string(index=False))


    haaland_goals_total = analysis_df["Gls"].sum()
    total_city_goals = analysis_df["GF"].sum()
    other_goals = total_city_goals - haaland_goals_total

    plt.style.use("default")


    create_bar_chart(
        performance_analysis["haaland_scored"],
        performance_analysis["points_per_match"],
        "Manchester City Points per Match",
        "Haaland",
        "Points per match",
        "points_per_match.png"
    )

    create_bar_chart(
        performance_analysis["haaland_scored"],
        performance_analysis["city_goals_per_match"],
        "Manchester City goals per match",
        "Haaland",
        "Goals per match",
        "goals_per_match.png"
    )

    create_bar_chart(
        top_opponents["opponent"],
        top_opponents["total_goals"],
        "Haaland's top3 scoring Opponents",
        "Opponent",
        "Goals",
        "top_scoring_opponents.png"
    )

    create_bar_chart(
        home_away_analysis["location"],
        home_away_analysis["goals_per_match"],
        "Haaland Goals per Match: Home vs Away",
        "Venue",
        "Goals per match",
        "home_away_goals.png"

    )

    create_bar_chart(
        performance_analysis["haaland_scored"],
        performance_analysis["win_rate"],
        "Manchester City Win Rate",
        "Haaland",
        "Win rate (%)",
        "ManCity_win_rate.png"

    )


    create_bar_chart(
        opponent_analysis["opponent_group"],
        opponent_analysis["haaland_goals_per_match"],    
        "Haaland Goals per Match by Opponent Group",
        "Opponent group",
        "Goals per match",
        "haaland_goals_per_opponent.png"
    )   



    plt.pie(
        [haaland_goals_total, other_goals],
        labels=["Haaland goals", "Other players"],
        autopct="%1.1f%%"

    )
    plt.title("Share of Manchester City's Goals")

    plt.savefig("charts/share_of_ManCity_goals.png", bbox_inches="tight",  dpi=300,)


    plt.show()

    conn.close()

if __name__ == "__main__":
    main()