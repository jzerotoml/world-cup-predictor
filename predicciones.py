from simulador import simular_goles, calcular_probabilidades
import pandas as pd
from difflib import get_close_matches

ranking = pd.read_csv("ranking_mundial_2026.csv")


def obtener_equipo(nombre):

    nombre = nombre.strip()

    fila = ranking[
        ranking["team"].str.lower() ==
        nombre.lower()
    ]

    if not fila.empty:
        return fila.iloc[0]

    sugerencias = get_close_matches(
        nombre,
        ranking["team"].tolist(),
        n=3,
        cutoff=0.6
    )

    print(f"\nEquipo no encontrado: {nombre}")

    if sugerencias:
        print("¿Quiso decir?")
        for s in sugerencias:
            print(f" - {s}")

    return None


def pedir_equipo(mensaje):

    while True:

        nombre = input(mensaje).strip()

        fila = ranking[
            ranking["team"].str.lower() ==
            nombre.lower()
        ]

        if not fila.empty:
            return fila.iloc[0]

        sugerencias = get_close_matches(
            nombre,
            ranking["team"].tolist(),
            n=1,
            cutoff=0.6
        )

        print(f"\nEquipo no encontrado: {nombre}")

        if sugerencias:

            respuesta = input(
                f"¿Quiso decir '{sugerencias[0]}'? (s/n): "
            )

            if respuesta.lower() == "s":

                fila = ranking[
                    ranking["team"] == sugerencias[0]
                ]

                return fila.iloc[0]

        print("Intente nuevamente.\n")


# -------------------------
# Pedir equipos
# -------------------------

fila_a = pedir_equipo("Equipo A: ")
fila_b = pedir_equipo("Equipo B: ")

if fila_a is None:
    exit()

if fila_b is None:
    exit()


# -------------------------
# Datos
# -------------------------

nombre_a = fila_a["team"]
nombre_b = fila_b["team"]

elo_a = fila_a["elo"]
elo_b = fila_b["elo"]


# -------------------------
# Probabilidades
# -------------------------

p1, empate, p2 = calcular_probabilidades(
    elo_a,
    elo_b
)


# -------------------------
# Simulación
# -------------------------

g_a, g_b, ganador = simular_goles(
    elo_a,
    elo_b,
    nombre_a,
    nombre_b
)


# -------------------------
# Mostrar resultados
# -------------------------

print("\n========== RESULTADO ==========\n")

print(f"{nombre_a} {g_a} - {g_b} {nombre_b}")
print(f"Ganador: {ganador}")

print("\nProbabilidades:")

print(f"{nombre_a}: {p1*100:.1f}%")
print(f"Empate: {empate*100:.1f}%")
print(f"{nombre_b}: {p2*100:.1f}%")