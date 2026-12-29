import math
import os
from pathlib import Path

from flask import Flask, request, jsonify, render_template
import pandas as pd
from werkzeug.exceptions import BadRequest
from simulador import simular_goles
from simulador import calcular_probabilidades


def parse_boolean_env(value):
    if value is None:
        return False
    return value.strip().lower() in {"1", "true", "yes", "on"}


app = Flask(__name__)
app.config["DEBUG"] = parse_boolean_env(os.getenv("FLASK_DEBUG"))


@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["X-Frame-Options"] = "DENY"
    return response

ROOT = Path(__file__).resolve().parent
RANKING_PATH = ROOT / "data" / "baselines" / "ranking_mundial_2026.csv"

# Cargar ranking UNA vez
ranking = pd.read_csv(RANKING_PATH)

def obtener_elo(nombre):

    fila = ranking[
        ranking["team"].str.lower() == nombre.lower()
    ]

    if fila.empty:
        return None

    try:
        elo = float(fila.iloc[0]["elo"])
    except (OverflowError, TypeError, ValueError):
        return None

    return elo if math.isfinite(elo) else None


def obtener_equipos():
    equipos = []
    equipos_vistos = set()

    for _, fila in ranking.iterrows():
        nombre = fila["team"]
        if not isinstance(nombre, str) or not nombre.strip():
            continue

        try:
            elo = float(fila["elo"])
        except (OverflowError, TypeError, ValueError):
            continue

        identificador = nombre.casefold()
        if math.isfinite(elo) and identificador not in equipos_vistos:
            equipos.append(nombre)
            equipos_vistos.add(identificador)

    return sorted(equipos, key=lambda equipo: (equipo.casefold(), equipo))


def _error_response(code, message, status):
    return jsonify({
        "error": {
            "code": code,
            "message": message,
        }
    }), status


def _team_error_response(nombre):
    team_names = ranking["team"].str.lower()
    if (team_names == nombre.lower()).any():
        return _error_response(
            "INVALID_TEAM_RATING",
            "The specified team does not have a valid Elo rating.",
            400,
        )

    return _error_response(
        "UNKNOWN_TEAM",
        "The specified team does not exist.",
        400,
    )


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predictions")
def predictions():
    return render_template("predictions.html")


@app.route("/methodology")
def methodology():
    return render_template("methodology.html")


@app.route("/teams", methods=["GET"])
def equipos_disponibles():
    return jsonify({"teams": obtener_equipos()})


# API endpoint
@app.route("/simular", methods=["POST"])
def simular():

    if not request.get_data(cache=True):
        return _error_response(
            "MISSING_BODY",
            "A JSON request body is required.",
            400,
        )

    if not request.is_json:
        return _error_response(
            "UNSUPPORTED_MEDIA_TYPE",
            "Content-Type must be application/json.",
            415,
        )

    try:
        data = request.get_json()
    except BadRequest:
        return _error_response(
            "INVALID_JSON",
            "The request body must contain valid JSON.",
            400,
        )

    if not isinstance(data, dict):
        return _error_response(
            "INVALID_JSON_PAYLOAD",
            "The JSON request body must be an object.",
            400,
        )

    for field in ("equipo_a", "equipo_b"):
        if field not in data:
            return _error_response(
                "MISSING_TEAM",
                f"The {field} field is required.",
                400,
            )
        if data[field] is None:
            return _error_response(
                "NULL_TEAM",
                f"The {field} field cannot be null.",
                400,
            )
        if not isinstance(data[field], str):
            return _error_response(
                "INVALID_TEAM_TYPE",
                f"The {field} field must be a string.",
                400,
            )
        if not data[field].strip():
            return _error_response(
                "EMPTY_TEAM",
                f"The {field} field cannot be empty.",
                400,
            )

    equipo_a = data["equipo_a"]
    equipo_b = data["equipo_b"]

    if equipo_a.casefold() == equipo_b.casefold():
        return _error_response(
            "SAME_TEAM",
            "A team cannot play against itself.",
            400,
        )

    elo_a = obtener_elo(equipo_a)
    if elo_a is None:
        return _team_error_response(equipo_a)

    elo_b = obtener_elo(equipo_b)
    if elo_b is None:
        return _team_error_response(equipo_b)

    p_a, p_empate, p_b = calcular_probabilidades(elo_a, elo_b)

    goles_a, goles_b, ganador = simular_goles(
        elo_a,
        elo_b,
        equipo_a,
        equipo_b
    )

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
    app.run(debug=app.config["DEBUG"])
