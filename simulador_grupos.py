import itertools
import pandas as pd
from simulador import simular_goles

# Cargar ranking ELO
ranking = pd.read_csv("ranking_mundial_2026.csv")

elos = dict(zip(ranking["team"], ranking["elo"]))

# Grupo de prueba

grupo_a = [
    "Spain",
    "Mexico",
    "Japan",
    "South Africa"
]


# Crear tabla del grupo

def crear_tabla(equipos):
    tabla = {}

    for equipo in equipos:
        tabla[equipo] = {
            "PTS": 0,
            "GF": 0,
            "GC": 0
        }

    return tabla


tabla = crear_tabla(grupo_a)


# Generar partidos

partidos = list(itertools.combinations(grupo_a, 2))


# Simulación de partidos

for equipo_a, equipo_b in partidos:

    elo_a = elos[equipo_a]
    elo_b = elos[equipo_b]

    goles_a, goles_b, _ = simular_goles(elo_a, elo_b)

    print(f"{equipo_a} {goles_a} - {goles_b} {equipo_b}")

    # GF y GC
    tabla[equipo_a]["GF"] += goles_a
    tabla[equipo_a]["GC"] += goles_b

    tabla[equipo_b]["GF"] += goles_b
    tabla[equipo_b]["GC"] += goles_a

    # Puntos
    if goles_a > goles_b:
        tabla[equipo_a]["PTS"] += 3

    elif goles_b > goles_a:
        tabla[equipo_b]["PTS"] += 3

    else:
        tabla[equipo_a]["PTS"] += 1
        tabla[equipo_b]["PTS"] += 1


# Diferencia de goles

for equipo in tabla:
    tabla[equipo]["DG"] = (
        tabla[equipo]["GF"] - tabla[equipo]["GC"]
    )


# Clasificación final

clasificacion = sorted(
    tabla.items(),
    key=lambda x: (
        x[1]["PTS"],
        x[1]["DG"],
        x[1]["GF"]
    ),
    reverse=True
)


# Output

print("\nGRUPO FINAL\n")

pos = 1

for equipo, stats in clasificacion:
    print(
        f"{pos}. {equipo} "
        f"{stats['PTS']} pts "
        f"GF:{stats['GF']} "
        f"GC:{stats['GC']} "
        f"DG:{stats['DG']}"
    )
    pos += 1