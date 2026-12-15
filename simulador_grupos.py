import itertools
from pathlib import Path

import pandas as pd

from simulador import simular_goles


ROOT = Path(__file__).resolve().parent
RANKING_PATH = ROOT / "data" / "baselines" / "ranking_mundial_2026.csv"
ranking = pd.read_csv(RANKING_PATH)
elos = dict(zip(ranking["team"], ranking["elo"]))

grupo_a = [
    "Spain",
    "Mexico",
    "Japan",
    "South Africa",
]


def crear_tabla(equipos):
    tabla = {}

    for equipo in equipos:
        tabla[equipo] = {
            "PTS": 0,
            "GF": 0,
            "GC": 0,
        }

    return tabla


def simular_grupo():
    tabla = crear_tabla(grupo_a)
    resultados = []

    for equipo_a, equipo_b in itertools.combinations(grupo_a, 2):
        elo_a = elos[equipo_a]
        elo_b = elos[equipo_b]
        goles_a, goles_b, _ = simular_goles(
            elo_a,
            elo_b,
            equipo_a,
            equipo_b,
        )

        resultados.append((equipo_a, goles_a, goles_b, equipo_b))

        tabla[equipo_a]["GF"] += goles_a
        tabla[equipo_a]["GC"] += goles_b
        tabla[equipo_b]["GF"] += goles_b
        tabla[equipo_b]["GC"] += goles_a

        if goles_a > goles_b:
            tabla[equipo_a]["PTS"] += 3
        elif goles_b > goles_a:
            tabla[equipo_b]["PTS"] += 3
        else:
            tabla[equipo_a]["PTS"] += 1
            tabla[equipo_b]["PTS"] += 1

    for stats in tabla.values():
        stats["DG"] = stats["GF"] - stats["GC"]

    clasificacion = sorted(
        tabla.items(),
        key=lambda item: (
            item[1]["PTS"],
            item[1]["DG"],
            item[1]["GF"],
        ),
        reverse=True,
    )

    return resultados, tabla, clasificacion


def main():
    resultados, _, clasificacion = simular_grupo()

    for equipo_a, goles_a, goles_b, equipo_b in resultados:
        print(f"{equipo_a} {goles_a} - {goles_b} {equipo_b}")

    print("\nGRUPO FINAL\n")

    for posicion, (equipo, stats) in enumerate(clasificacion, start=1):
        print(
            f"{posicion}. {equipo} "
            f"{stats['PTS']} pts "
            f"GF:{stats['GF']} "
            f"GC:{stats['GC']} "
            f"DG:{stats['DG']}"
        )


if __name__ == "__main__":
    main()
