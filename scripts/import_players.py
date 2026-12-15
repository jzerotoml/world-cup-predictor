import os
import json
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLAYERS_PATH = ROOT / "data" / "processed" / "jugadores_con_nacion.json"


def main():
    import psycopg2
    from dotenv import load_dotenv

    load_dotenv()

    with PLAYERS_PATH.open("r", encoding="utf-8") as file:
        datos = json.load(file)

    conn = psycopg2.connect(
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        host=os.environ["DB_HOST"],
        port=int(os.environ["DB_PORT"]),
    )

    cur = conn.cursor()
    cur.execute("SELECT id_equipo, nombre FROM equipos")
    equipo_map = {nombre: id_equipo for id_equipo, nombre in cur.fetchall()}

    datos = [
        obj for obj in datos
        if obj.get("NOMBRE DEL JUGADOR") not in (None, "", "null")
    ]

    try:
        for obj in datos:
            fecha_raw = obj.get("FN")
            fecha_formateada = None
            if fecha_raw:
                try:
                    fecha_formateada = datetime.strptime(
                        fecha_raw,
                        "%d/%m/%Y",
                    ).date()
                except ValueError:
                    fecha_formateada = None

            nombre_pais = obj.get("NACION")
            if nombre_pais:
                nombre_pais = nombre_pais.strip()

            id_equipo = equipo_map.get(nombre_pais)

            cur.execute(
                """
                INSERT INTO jugadores (
                    dorsal,
                    nombre,
                    posicion,
                    fecha_nacimiento,
                    club,
                    altura_cm,
                    id_equipo
                )
                VALUES (%s,%s,%s,%s,%s,%s,%s)
                """,
                (
                    obj.get("#"),
                    obj.get("NOMBRE DEL JUGADOR"),
                    obj.get("POS"),
                    fecha_formateada,
                    obj.get("CLUB"),
                    obj.get("ESTATURA (CM)"),
                    id_equipo,
                ),
            )
        conn.commit()
    finally:
        cur.close()
        conn.close()

    print("Insercion completada correctamente en PostgreSQL")


if __name__ == "__main__":
    main()
