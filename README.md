# World Cup 2026 Predictor

![Version](https://img.shields.io/badge/version-0.2.0-blue)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![Flask](https://img.shields.io/badge/Framework-Flask-black)
![Tests](https://img.shields.io/badge/tests-59%20passing-brightgreen)
![Model](https://img.shields.io/badge/model-Elo-orange)
![Status](https://img.shields.io/badge/status-active%20development-yellow)

A football prediction and simulation application for the FIFA World Cup 2026, powered by an Elo-based statistical model and stochastic match simulation.

Originally developed in June 2026, the project is undergoing progressive restoration and modernization, establishing a reproducible statistical baseline for future model evaluation and Machine Learning experimentation.

## Overview

World Cup 2026 Predictor estimates match outcome probabilities using the relative Elo ratings of national football teams and generates simulated match results through a stochastic scoring mechanism.

The project combines statistical modeling, backend development, data engineering, and web technologies within a single application.

## Current Features

- Interactive web-based match predictor.
- Dynamic catalog of 48 national teams.
- Win, draw, and loss probability estimation.
- Stochastic match score simulation.
- Experimental group-stage simulator.
- Command-line match prediction.
- Historical football datasets.
- Protected Elo ranking baselines.
- Spanish-language web interface.
- Structured API input validation.
- Automated regression testing.
- Optional PostgreSQL data engineering utilities.

## Statistical Methodology

### Elo Rating System

The prediction model uses an adapted Elo rating system to represent the relative strength of national teams.

The expected score for Team A is calculated as:

$$
E_A = \frac{1}{1 + 10^{(R_B-R_A)/400}}
$$

Where:

- $R_A$ represents the Elo rating of Team A.
- $R_B$ represents the Elo rating of Team B.
- $E_A$ represents the expected score of Team A.

Historical rating updates follow the Elo update principle:

$$
R'_A = R_A + K(S_A-E_A)
$$

The legacy implementation incorporates competition-dependent update factors and goal-difference adjustments.

### Match Outcome Estimation

The application extends the Elo expected score with a heuristic draw probability and normalizes the resulting values into three possible outcomes:

- Team A victory.
- Draw.
- Team B victory.

### Stochastic Score Simulation

Match scores are generated using randomized outcome selection and heuristic goal distributions.

The current implementation represents a statistical baseline rather than a trained Machine Learning model.

Future versions will investigate alternative probability distributions, calibration methods, parameter optimization, and Machine Learning approaches.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming language | Python |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript, Jinja2 |
| Data processing | pandas |
| Database | PostgreSQL |
| Database connectivity | SQLAlchemy, psycopg2 |
| Statistical modeling | Elo rating system, stochastic simulation |
| Testing | Python unittest, Flask test client |
| Version control | Git, GitHub |
| Configuration | Environment variables |

## Repository Structure

```text
world-cup-predictor/
├── app.py
├── simulador.py
├── simulador_grupos.py
├── data/
│   ├── baselines/
│   ├── raw/
│   └── processed/
├── scripts/
├── tests/
├── docs/
├── static/
├── templates/
├── requirements.txt
├── requirements-data.txt
├── .env.example
├── .gitattributes
├── .gitignore
├── README.md
└── CHANGELOG.md
```

| Directory | Responsibility |
|---|---|
| `data/baselines/` | Protected historical Elo rankings |
| `data/raw/` | Historical datasets and source documents |
| `data/processed/` | Processed and enriched datasets |
| `scripts/` | Independent utilities and data engineering scripts |
| `tests/` | Automated regression tests |
| `docs/` | Technical documentation |
| `static/` | Stylesheets, JavaScript, and multimedia resources |
| `templates/` | Flask HTML templates |

## Installation

### Prerequisites

- Python 3.13 recommended.
- Git.
- PostgreSQL, only for optional data engineering operations.

### Clone the Repository

```bash
git clone https://github.com/jzerotoml/world-cup-predictor.git
cd world-cup-predictor
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Windows Git Bash:

```bash
source .venv/Scripts/activate
```

Linux and macOS:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Run the Application

```bash
python app.py
```

Open the application at:

`http://127.0.0.1:5000`

The web application does not require an active PostgreSQL database.

## Usage

### Web Application

Select two national teams to obtain estimated match outcome probabilities and a simulated final score.

### Command-Line Predictor

```bash
python -m scripts.predict_match
```

### Experimental Group Simulator

```bash
python simulador_grupos.py
```

The group simulator currently operates as an experimental standalone utility and is not yet integrated into the web interface.

### API Diagnostic Utility

With the Flask application running:

```bash
python -m scripts.diagnose_api
```

## API Reference

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application homepage |
| GET | `/predictions` | Match prediction interface |
| GET | `/teams` | Available national teams |
| POST | `/simular` | Match probability and score simulation |

### Example Request

```bash
curl -X POST http://127.0.0.1:5000/simular \
  -H "Content-Type: application/json" \
  -d '{"equipo_a":"Spain","equipo_b":"Brazil"}'
```

Team identifiers must match the canonical names provided by the team catalog.

## Datasets

The repository contains historical football data and preserved artifacts from the original implementation.

| Dataset | Records |
|---|---:|
| Operational Elo ranking | 48 |
| Secondary Elo ranking | 284 |
| Historical match results | 49,365 |
| Historical goalscorers | 47,601 |
| Penalty shootouts | 678 |
| Historical team names | 36 |
| Original player records | 1,248 |
| Enriched player records | 1,248 |

The two Elo rankings are protected through SHA-256 integrity checks and overwrite prevention mechanisms.

The historical datasets are preserved for future statistical analysis, reproducibility, and model development.

Dataset provenance, temporal coverage, and redistribution rights require further verification.

See [Dataset Documentation](docs/DATASETS.md) and [Baseline Documentation](docs/BASELINE.md).

## Optional Data Engineering Environment

Install the additional dependencies:

```bash
python -m pip install -r requirements-data.txt
```

Use `.env.example` as a reference for local database configuration.

The repository includes utilities for:

- Historical Elo ranking generation.
- Player data ingestion into PostgreSQL.

These utilities are not required to run the web application.

Database operations should only be performed after reviewing their configuration, data requirements, and potential effects.

The protected operational ranking must not be overwritten.

## Testing

Execute the complete automated regression suite:

```bash
python -m unittest discover -s tests -v
```

The v0.2.0 restoration includes 59 passing automated tests covering:

- Baseline integrity.
- Probability calculations.
- API response contracts.
- Input validation.
- Team catalog consistency.
- Static resources and navigation.
- Group-stage simulation.
- Security configuration.
- Spanish localization.
- Repository migration.

Dependency installation and consistency were also validated in an isolated virtual environment during the restoration process.

## Technical Documentation

- [Baseline and Integrity Protection](docs/BASELINE.md)
- [Application Configuration and Security](docs/CONFIGURATION.md)
- [Experimental Group Simulator](docs/GROUP_SIMULATOR.md)
- [Dataset Documentation](docs/DATASETS.md)
- [Changelog](CHANGELOG.md)

## Development Roadmap

### Functional Restoration — v0.2.0

Completed:

- Legacy application recovery.
- API contract correction.
- Automated regression testing.
- Dataset preservation.
- Security improvements.
- Spanish localization.
- Repository and dependency organization.

### Upcoming Development

- Unified visual identity and responsive interface.
- Match prediction page redesign.
- Improved probability and score visualization.
- National team and player information pages.
- Official group-stage information.
- Match calendar.
- Integrated group-stage simulation.
- Public application deployment.

### Future Research and Development

- Historical model evaluation.
- Temporal validation and leakage prevention.
- Probability calibration.
- Elo parameter optimization.
- Alternative goal-scoring models.
- Monte Carlo tournament simulation.
- Machine Learning model development.
- Comparative evaluation between statistical and Machine Learning approaches.

## Current Limitations

- The statistical model has not undergone comprehensive retrospective validation.
- Draw probabilities and goal distributions are heuristic.
- The Elo baseline provenance and exact temporal cutoff require further verification.
- Full tournament simulation is not yet implemented.
- PostgreSQL ingestion workflows require additional validation.
- The web interface is undergoing progressive redesign.
- Public deployment is pending.
- Third-party dataset and multimedia redistribution rights have not been fully verified.

Simulated results are probabilistic outputs and should not be interpreted as guaranteed real-world outcomes.

## Development Approach

The project follows an incremental software engineering workflow based on:

- Issue-driven development.
- Feature branches.
- Pull requests.
- Automated regression testing.
- Technical documentation.
- Data integrity verification.
- AI-assisted engineering with human review.

The original statistical methodology is preserved as a reference baseline for future improvements.

## Author

**Jonathan Gutiérrez**

Systems and Computing Engineering student at Universidad Tecnológica de Panamá (UTP).

Areas of interest include Artificial Intelligence, Machine Learning, Data Science, and Software Engineering.

GitHub: [jzerotoml](https://github.com/jzerotoml)

## License and Disclaimer

This is an independent educational and research-oriented project.

It is not affiliated with, endorsed by, or officially associated with FIFA.

Licensing and redistribution permissions for third-party datasets, documents, logos, and multimedia resources remain under review.

No blanket redistribution license is currently granted for the complete repository.