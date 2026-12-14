import os
import json
import psycopg2
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

# =========================
# 1. CARGAR JSON
# =========================
with open("jugadores_con_nacion.json", "r", encoding="utf-8") as f:
    datos = json.load(f)

# =========================
# 2. CONEXIÓN A POSTGRESQL
# =========================
conn = psycopg2.connect(
    dbname=os.environ["DB_NAME"],
    user=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
    host=os.environ["DB_HOST"],
    port=int(os.environ["DB_PORT"])
)

cur = conn.cursor()

# =========================
# 3. TRAER EQUIPOS (MAPA ID)
# =========================
cur.execute("SELECT id_equipo, nombre FROM equipos")
rows = cur.fetchall()

equipo_map = {nombre: id_equipo for id_equipo, nombre in rows}

# =========================
# 4. LIMPIAR DATOS BÁSICOS
# =========================
datos = [
    obj for obj in datos
    if obj.get("NOMBRE DEL JUGADOR") not in (None, "", "null")
]

# =========================
# 5. PROCESAR + INSERTAR
# =========================
for obj in datos:

    print("RAW NACION:", repr(obj.get("NACION")))
    print("MAP KEYS SAMPLE:", list(equipo_map.keys())[:5])
    print("RESULT:", equipo_map.get(obj.get("NACION")))
    print("------")
    
    # ---- FECHA (DD/MM/YYYY -> DATE)
    fecha_raw = obj.get("FN")
    fecha_formateada = None

    if fecha_raw:
        try:
            fecha_formateada = datetime.strptime(fecha_raw, "%d/%m/%Y").date()
        except:
            fecha_formateada = None

    # ---- MAPEAR PAÍS A ID
    nombre_pais = obj.get("NACION")

    if nombre_pais:
        nombre_pais = nombre_pais.strip()

    id_equipo = equipo_map.get(nombre_pais)

    if id_equipo is None:
        print(" NO MATCH:", repr(nombre_pais))
    

    # ---- INSERT EN BD
    cur.execute("""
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
    """, (
        obj.get("#"),                 # dorsal
        obj.get("NOMBRE DEL JUGADOR"),
        obj.get("POS"),              # posicion
        fecha_formateada,
        obj.get("CLUB"),
        obj.get("ESTATURA (CM)"),
        id_equipo
    )) 
# =========================
# 6. GUARDAR CAMBIOS
# =========================
conn.commit()

cur.close()
conn.close()

print(" Inserción completada correctamente en PostgreSQL")