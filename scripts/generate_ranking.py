from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_PATH = ROOT / "data" / "baselines" / "ranking_mundial_2026.csv"

if OUTPUT_PATH.exists():
    raise SystemExit(
        f"Refusing to overwrite protected operational baseline: {OUTPUT_PATH}"
    )


def main():
    import os
    import pandas as pd
    from dotenv import load_dotenv
    from sqlalchemy import create_engine, URL

    load_dotenv()

    url = URL.create(
        drivername="postgresql+psycopg2",
        username=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        host=os.environ["DB_HOST"],
        port=int(os.environ["DB_PORT"]),
        database=os.environ["DB_NAME"],
    )

    engine = create_engine(url)

    matches = pd.read_sql(
        """
        SELECT
            p.fecha,
            p.home_team,
            p.away_team,
            p.home_score,
            p.away_score,
            p.tournament
        FROM partidos_historial p
        WHERE p.fecha >= '2018-01-01'
        AND p.tournament IN (
            'FIFA World Cup',
            'FIFA World Cup qualification',
            'UEFA Euro',
            'UEFA Euro qualification',
            'Copa América',
            'Copa América qualification',
            'UEFA Nations League',
            'CONCACAF Nations League',
            'African Cup of Nations',
            'African Cup of Nations qualification',
            'AFC Asian Cup',
            'AFC Asian Cup qualification',
            'Gold Cup',
            'Friendly'
        )
        AND p.home_team IN (SELECT nombre FROM equipos)
        AND p.away_team IN (SELECT nombre FROM equipos)
        ORDER BY p.fecha
        """,
        engine,
    )

    print(f"\nPartidos analizados: {len(matches)}")

    def get_k(tournament):
        if tournament == "FIFA World Cup":
            return 100
        if tournament == "UEFA Euro":
            return 80
        if tournament == "Copa América":
            return 80
        if tournament == "African Cup of Nations":
            return 70
        if tournament == "FIFA World Cup qualification":
            return 60
        if tournament in (
            "UEFA Nations League",
            "CONCACAF Nations League",
            "AFC Asian Cup",
        ):
            return 50
        if "qualification" in tournament:
            return 20
        if tournament == "Friendly":
            return 10
        return 20

    def update_elo(elo_home, elo_away, goals_home, goals_away, k):
        expected_home = 1 / (1 + 10 ** ((elo_away - elo_home) / 400))
        expected_away = 1 - expected_home

        if goals_home > goals_away:
            result_home, result_away = 1, 0
        elif goals_home < goals_away:
            result_home, result_away = 0, 1
        else:
            result_home, result_away = 0.5, 0.5

        goal_difference = abs(goals_home - goals_away)
        k *= 1 + (goal_difference * 0.10)

        new_home = elo_home + k * (result_home - expected_home)
        new_away = elo_away + k * (result_away - expected_away)
        return new_home, new_away

    teams = set(matches["home_team"]).union(set(matches["away_team"]))
    ratings = {team: 1500 for team in teams}

    for _, match in matches.iterrows():
        home = match["home_team"]
        away = match["away_team"]
        k = get_k(match["tournament"])
        ratings[home], ratings[away] = update_elo(
            ratings[home],
            ratings[away],
            match["home_score"],
            match["away_score"],
            k,
        )

    ranking = pd.DataFrame(ratings.items(), columns=["team", "elo"])
    ranking = ranking.sort_values(by="elo", ascending=False)

    print(sorted(matches["home_team"].unique()))
    print("\n TOP DE SELEcciones\n")
    for index, (_, row) in enumerate(ranking.iterrows(), start=1):
        print(f"{index}. {row['team']}")

    ranking.to_csv(
        OUTPUT_PATH,
        index=False,
        encoding="utf-8-sig",
        mode="x",
    )
    print("\nCSV generado correctamente.")


if __name__ == "__main__":
    main()
