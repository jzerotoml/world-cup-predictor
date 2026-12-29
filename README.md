# World Cup 2026 Predictor

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Flask](https://img.shields.io/badge/Framework-Flask-black)
![Tests](https://img.shields.io/badge/tests-61%20passing-brightgreen)
![Model](https://img.shields.io/badge/model-Elo-orange)

World Cup 2026 Predictor es una aplicación educativa de simulación y estimación probabilística de partidos de fútbol. Utiliza ratings Elo, una probabilidad heurística de empate y reglas estocásticas para generar un marcador posible.

El sistema es un modelo matemático, probabilístico y heurístico. No es un modelo entrenado de Machine Learning y no declara métricas de precisión predictiva.

## Funcionalidades actuales

- Inicio editorial con explicación breve del proyecto.
- Predictor de partidos entre las 48 selecciones del ranking operativo.
- Probabilidades de victoria, empate y victoria del equipo visitante.
- Marcador simulado y visualización de probabilidades.
- Página de Metodología con explicación del modelo y sus limitaciones.
- Interfaz en español, responsive y con navegación accesible.
- API Flask con validación estructurada de entradas.

El alcance funcional de v1.0.0 está limitado a Inicio, Predictor y Metodología. Ranking Elo, Calendario y Sedes no son páginas de la interfaz actual.

## Capturas y referencias visuales

Las referencias aprobadas se encuentran en [`docs/design/references/`](docs/design/references/). Son documentación visual y no se sirven directamente en la aplicación.

## Stack tecnológico

| Área | Tecnología |
|---|---|
| Backend | Flask 3.1.3 |
| Templates | Jinja2 3.1.6 |
| Frontend | HTML semántico, CSS nativo y JavaScript nativo |
| Datos | pandas 3.1.2 y archivos CSV/JSON/PDF |
| Pruebas | `unittest` y Flask test client |
| Runtime recomendado | Python 3.13 |

No se utilizan frameworks frontend ni dependencias JavaScript externas.

## Arquitectura del repositorio

```text
world-cup-predictor/
├── app.py                         # Flask, páginas y API
├── simulador.py                   # Probabilidades y simulación de goles
├── simulador_grupos.py            # Utilidad experimental independiente
├── data/                          # Baselines y datasets históricos
├── docs/                          # Documentación técnica y diseño
├── scripts/                       # Utilidades independientes
├── static/                        # CSS, JavaScript, hero y banderas
├── templates/                     # Layout y páginas Jinja2
├── tests/                         # Regresión, seguridad y contratos
├── requirements.txt
└── CHANGELOG.md
```

`templates/base.html` carga `styles.css` como punto de entrada y los módulos CSS en orden: `tokens.css`, `base.css`, `layout.css`, `components.css` y la hoja específica de cada página. Navbar y footer se reutilizan mediante `{% include %}`. La documentación está en [`docs/design/design-system.md`](docs/design/design-system.md).

## Fundamentos matemáticos

### Rating Elo

El predictor utiliza el rating Elo operativo almacenado en `data/baselines/ranking_mundial_2026.csv`. Para dos equipos A y B, la expectativa de A es:

```text
E_A = 1 / (1 + 10^((R_B - R_A) / 400))
```

En la aplicación web estos ratings se cargan al iniciar Flask. La simulación no actualiza el ranking.

### Probabilidades de resultado

El código calcula `prob_a = E_A` y `prob_b = 1 - prob_a`. La probabilidad heurística de empate es:

```text
empate = 0.12 + (1 - abs(prob_a - prob_b)) * 0.18
```

Las tres cantidades se normalizan dividiéndolas por su suma. El endpoint `/simular` devuelve `prob_a`, `prob_empate` y `prob_b`.

### Simulación de goles

Se selecciona aleatoriamente victoria, empate o derrota con las probabilidades normalizadas. La diferencia absoluta de Elo fija un margen máximo de 1, 2, 3 o 4 goles según cuatro rangos. En empate se elige un marcador común entre 0 y 3 con pesos `[30, 45, 20, 5]`. Para el equipo perdedor se eligen 0, 1 o 2 goles con pesos `[60, 30, 10]`, y el ganador recibe un margen entero entre 1 y el máximo correspondiente.

La aleatoriedad no utiliza una semilla registrada, por lo que una simulación individual no es reproducible solo con los ratings.

## Fuentes de datos

El ranking operativo contiene 48 selecciones y el ranking secundario 284. El repositorio también conserva resultados históricos, goleadores, tandas de penaltis, nombres anteriores y registros de jugadores. El inventario y sus consumidores están documentados en [`docs/DATASETS.md`](docs/DATASETS.md).

La procedencia exacta, fecha de corte y derechos de redistribución de varios datasets requieren verificación adicional; no se asumen licencias no documentadas.

## Supuestos y limitaciones

- El baseline Elo no ha sido sometido a una evaluación retrospectiva completa.
- El empate y la distribución de goles son heurísticos.
- No se han evaluado métricas de precisión, calibración o rendimiento predictivo.
- La simulación de torneo y la integración del simulador de grupos no forman parte de la interfaz web.
- La aplicación local utiliza el servidor de desarrollo de Flask; una publicación requiere infraestructura WSGI y proxy HTTPS mantenidos.

## Instalación y ejecución local

Requisitos: Python 3.13 y Git.

```bash
git clone https://github.com/jzerotoml/world-cup-predictor.git
cd world-cup-predictor
python -m venv .venv
python -m pip install -r requirements.txt
python app.py
```

En Windows PowerShell activa el entorno con `.venv\Scripts\Activate.ps1`; en Linux/macOS usa `source .venv/bin/activate`. Abre `http://127.0.0.1:5000`. La aplicación web no requiere PostgreSQL.

Las dependencias opcionales de ingeniería de datos están en `requirements-data.txt`.

## Rutas y API

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/` | Inicio |
| GET | `/predictions` | Predictor |
| GET | `/methodology` | Metodología |
| GET | `/teams` | Catálogo canónico de selecciones |
| POST | `/simular` | Probabilidades y marcador simulado |

Ejemplo:

```bash
curl -X POST http://127.0.0.1:5000/simular \
  -H "Content-Type: application/json" \
  -d '{"equipo_a":"Spain","equipo_b":"Brazil"}'
```

## Pruebas

```bash
python -m unittest discover -s tests -v
```

La suite cubre integridad de baselines y datasets, probabilidades, validación API, catálogo de equipos, navegación, seguridad, localización, migración y simulación de grupos.

## Despliegue en Azure

El repositorio contiene un workflow de GitHub Actions en `.github/workflows/main_world-cup-predictor.yml` configurado para construir y desplegar a Azure Web App cuando se ejecuta sobre `main`. Depende de secretos e infraestructura de Azure; su presencia no constituye una publicación de v0.3.0. El despliegue debe revisarse y autorizarse por separado.

## Roadmap

- Mantener y validar la base estadística existente.
- Verificar procedencia y licencias de datasets históricos.
- Evaluar retrospectivamente probabilidades y calibración.
- Considerar mejoras del modelo solo después de definir un protocolo de evaluación.
- Ampliar funcionalidades fuera de Inicio, Predictor y Metodología solo mediante tareas autorizadas.

## Licencias, atribuciones y autoría

Es un proyecto educativo y de investigación independiente, no afiliado ni respaldado por FIFA.

Las banderas SVG locales proceden de [`lipis/flag-icons`](https://github.com/lipis/flag-icons) y conservan su licencia MIT en `static/images/flags/LICENSE.flag-icons.txt`. Los derechos de redistribución de los datasets históricos deben verificarse antes de cualquier distribución pública.

Autor: **Jonathan Gutiérrez**, estudiante de Ingeniería de Sistemas y Computación en la Universidad Tecnológica de Panamá (UTP).

GitHub: [jzerotoml](https://github.com/jzerotoml)
