import random
import math
import numpy as np


# ---------------------------------
# PROBABILIDADES ELO
# ---------------------------------

def calcular_probabilidades(elo_a, elo_b):
    """Return normalized probabilities in (team A win, draw, team B win) order."""

    prob_a = 1 / (1 + 10 ** ((elo_b - elo_a) / 400))
    prob_b = 1 - prob_a

    empate = 0.12 + (1 - abs(prob_a - prob_b)) * 0.18

    total = prob_a + prob_b + empate

    return (
        prob_a / total,
        empate / total,
        prob_b / total
    )


# ---------------------------------
# SIMULACIÓN DE GOLES
# ---------------------------------

def simular_goles(elo_a, elo_b, equipo_a, equipo_b):

    prob_a, prob_empate, prob_b = calcular_probabilidades(
        elo_a,
        elo_b
    )

    r = random.random()

    # ---------------------------------
    # DECIDIR RESULTADO
    # ---------------------------------

    if r < prob_a:
        ganador = equipo_a

    elif r < prob_a + prob_empate:
        ganador = "Empate"

    else:
        ganador = equipo_b


    # ---------------------------------
    # DIFERENCIA DE NIVEL
    # ---------------------------------

    diferencia = abs(elo_a - elo_b)

    if diferencia < 50:
        margen_max = 1
    elif diferencia < 120:
        margen_max = 2
    elif diferencia < 220:
        margen_max = 3
    else:
        margen_max = 4


    # ---------------------------------
    # EMPATE
    # ---------------------------------

    if ganador == "Empate":

        goles = random.choices(
            [0, 1, 2, 3],
            weights=[30, 45, 20, 5]
        )[0]

        return goles, goles, ganador


    # ---------------------------------
    # GANA EQUIPO A
    # ---------------------------------

    if ganador == equipo_a:

        goles_b = random.choices(
            [0, 1, 2],
            weights=[60, 30, 10]
        )[0]

        goles_b = min(goles_b, 2)

        margen = random.randint(1, margen_max)

        goles_a = goles_b + margen

        return goles_a, goles_b, ganador


    # ---------------------------------
    # GANA EQUIPO B
    # ---------------------------------

    goles_a = random.choices(
        [0, 1, 2],
        weights=[60, 30, 10]
    )[0]

    goles_a = min(goles_a, 2)

    margen = random.randint(1, margen_max)

    goles_b = goles_a + margen

    return goles_a, goles_b, ganador