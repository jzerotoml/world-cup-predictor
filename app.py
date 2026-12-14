from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import pandas as pd
from simulador import simular_goles
from simulador import calcular_probabilidades

app = Flask(__name__)
CORS(app)

# Cargar ranking UNA vez
ranking = pd.read_csv("ranking_mundial_2026.csv")

def obtener_elo(nombre):

    fila = ranking[
        ranking["team"].str.lower() == nombre.lower()
    ]

    if fila.empty:
        return None

    return float(fila.iloc[0]["elo"])

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predictions")
def predictions():
    return render_template("predictions.html")

# API endpoint
@app.route("/simular", methods=["POST"])
def simular():

    data = request.json
    equipo_a = data["equipo_a"]
    equipo_b = data["equipo_b"]

    elo_a = obtener_elo(equipo_a)
    elo_b = obtener_elo(equipo_b)

    # 1. probabilidades
    p_a, p_empate, p_b = calcular_probabilidades(elo_a, elo_b)

    # 2. goles
    goles_a, goles_b, ganador = simular_goles(
        elo_a,
        elo_b,
        equipo_a,
        equipo_b
    )

    # 3. respuesta final
    return jsonify({
        "equipo_a": equipo_a,
        "equipo_b": equipo_b,
        "prob_a": p_a,
        "prob_empate": p_empate,
        "prob_b": p_b,
        "goles_a": goles_a,
        "goles_b": goles_b,
        "resultado": ganador
    })


if __name__ == "__main__":
    app.run(debug=True)