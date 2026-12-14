from pathlib import Path

OUTPUT_PATH = Path(__file__).resolve().with_name("ranking_mundial_2026.csv")

if OUTPUT_PATH.exists():
    raise SystemExit(
        f"Refusing to overwrite protected operational baseline: {OUTPUT_PATH}"
    )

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
    database=os.environ["DB_NAME"]
)

engine = create_engine(url)

DF = pd.read_sql("""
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

AND p.home_team IN (
    SELECT nombre
    FROM equipos
)

AND p.away_team IN (
    SELECT nombre
    FROM equipos
)

ORDER BY p.fecha
""", engine)

print(f"\nPartidos analizados: {len(DF)}")

def get_k(tournament):

    if tournament == "FIFA World Cup":
        return 100

    elif tournament == "UEFA Euro":
        return 80

    elif tournament == "Copa América":
        return 80

    elif tournament == "African Cup of Nations":
        return 70

    elif tournament == "FIFA World Cup qualification":
        return 60
    
    elif tournament == "UEFA Nations League":
        return 50

    elif tournament == "CONCACAF Nations League":
        return 50

    elif tournament == "AFC Asian Cup":
        return 50

    elif "qualification" in tournament:
        return 20   

    elif tournament == "Friendly":
        return 10

    else:
        return 20



def update_elo(elo_local, elo_visita, goles_local, goles_visita, k):

    exp_local = 1 / (
        1 + 10 ** ((elo_visita - elo_local) / 400)
    )

    exp_visita = 1 - exp_local

    if goles_local > goles_visita:

        resultado_local = 1
        resultado_visita = 0

    elif goles_local < goles_visita:

        resultado_local = 0
        resultado_visita = 1

    else:

        resultado_local = 0.5
        resultado_visita = 0.5

    diferencia = abs(
        goles_local - goles_visita
    )

    multiplicador = 1 + (
        diferencia * 0.10
    )

    k = k * multiplicador

    nuevo_local = elo_local + (
        k * (resultado_local - exp_local)
    )

    nuevo_visita = elo_visita + (
        k * (resultado_visita - exp_visita)
    )

    return nuevo_local, nuevo_visita


equipos = set(DF["home_team"]).union(
    set(DF["away_team"])
)

ratings = {}

for equipo in equipos:
    ratings[equipo] = 1500

for _, partido in DF.iterrows():

    local = partido["home_team"]
    visita = partido["away_team"]

    goles_local = partido["home_score"]
    goles_visita = partido["away_score"]

    k = get_k(
        partido["tournament"]
    )

    ratings[local], ratings[visita] = update_elo(
        ratings[local],
        ratings[visita],
        goles_local,
        goles_visita,
        k
    )

ranking = pd.DataFrame(
    ratings.items(),
    columns=["team", "elo"]
)

ranking = ranking.sort_values(
    by="elo",
    ascending=False
)

print(sorted(DF["home_team"].unique()))

print("\n TOP DE SELECCIONES\n")
for i, (_, fila) in enumerate(ranking.iterrows(), start=1):
    print(f"{i}. {fila['team']}")

ranking.to_csv(
    OUTPUT_PATH,
    index=False,
    encoding="utf-8-sig",
    mode="x"
)

print("\nCSV generado correctamente.")