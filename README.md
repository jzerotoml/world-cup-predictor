# World Cup 2026 Predictor

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Flask](https://img.shields.io/badge/Framework-Flask-black)
![Tests](https://img.shields.io/badge/tests-62%20passing-brightgreen)
![Model](https://img.shields.io/badge/Model-Elo-orange)
![Azure](https://img.shields.io/badge/Cloud-Microsoft%20Azure-0078D4)
![Deployment](https://img.shields.io/badge/Deployment-GitHub%20Actions-2088FF)

A web-based football prediction application that uses Elo ratings, probabilistic modeling, and stochastic match simulations to estimate match outcomes between the 48 national teams in its operational ranking.

Developed as an independent educational and research project.

## 🌐 Live Demo

**[Launch World Cup 2026 Predictor](YOUR_AZURE_APP_URL)**

The application is hosted on Microsoft Azure App Service and deployed automatically through GitHub Actions.

No installation or registration is required.

## How to Use

1. Open the live application.
2. Navigate to the Predictor page.
3. Select two different national teams.
4. Click the simulation button.
5. Explore the simulated score and the probabilities of each possible match outcome.
6. Run additional simulations to explore different possible results.

Visit the Methodology page to learn how the mathematical model works, including its assumptions, equations, and limitations.

The application interface is currently available in Spanish.

## Features

- Match simulation between 48 national teams.
- Elo-based probability estimation.
- Home win, draw, and away win probabilities.
- Stochastic score generation.
- Visual probability distribution.
- Technical methodology page.
- Responsive and accessible user interface.
- Persistent navigation across pages.
- REST-style HTTP API with structured input validation.
- Automated cloud deployment.
- Automated regression and data integrity tests.

The application consists of three main pages: Home, Predictor, and Methodology.

## Getting Started

### Prerequisites

- Python 3.13
- Git
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/jzerotoml/world-cup-predictor.git
cd world-cup-predictor
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment using the appropriate command for your operating system.

**Windows — Git Bash**

```bash
source .venv/Scripts/activate
```

**Windows — PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

Optional data engineering dependencies are available in `requirements-data.txt`.

The web application does not require PostgreSQL.

### 4. Run the Application

```bash
python -m flask --app app run
```

Open the following address in your browser:

http://127.0.0.1:5000

For local development with automatic reloading:

```bash
python -m flask --app app run --debug
```

The Flask development server is intended for local development only.

## Technology Stack

| Layer | Technology |
|---|---|
| Programming Language | Python 3.13 |
| Backend | Flask 3.1.3 |
| Template Engine | Jinja2 3.1.6 |
| Frontend | HTML, CSS, JavaScript |
| Data Processing | pandas 3.1.2 |
| Data Storage | CSV, JSON, PDF |
| Testing | unittest, Flask Test Client |
| Version Control | Git, GitHub |
| Deployment Automation | GitHub Actions |
| Cloud Infrastructure | Microsoft Azure App Service |

The frontend uses native web technologies without external JavaScript frameworks or libraries.

## Repository Architecture

```text
world-cup-predictor/
├── .github/
│   └── workflows/             # Deployment automation
├── data/                      # Baselines and historical datasets
├── docs/                      # Technical and design documentation
├── scripts/                   # Independent utilities
├── static/                    # CSS, JavaScript and visual assets
├── templates/                 # Jinja2 layouts and pages
├── tests/                     # Automated regression tests
├── app.py                     # Flask application and HTTP API
├── simulador.py               # Probability and score simulation
├── simulador_grupos.py         # Experimental group simulation utility
├── requirements.txt           # Application dependencies
├── requirements-data.txt      # Optional data engineering dependencies
├── CHANGELOG.md
└── README.md
```

### Frontend Architecture

The application uses a shared Jinja2 layout with reusable navigation and footer components.

Its modular CSS architecture separates design tokens, base styles, layouts, reusable components, and page-specific styles.

Additional documentation is available in the [Design System](docs/design/design-system.md).

Approved visual references are available in [docs/design/references/](docs/design/references/). These are design documentation assets rather than resources served directly by the application.

## Mathematical Model

The predictor is a mathematical, probabilistic, and heuristic model.

It is not a trained Machine Learning model and does not claim validated predictive accuracy.

### Elo Rating System

The application uses the operational Elo ratings stored in:

`data/baselines/ranking_mundial_2026.csv`

For two teams, A and B, the expected score of team A is calculated as:

```text
E_A = 1 / (1 + 10^((R_B - R_A) / 400))
```

Where:

- `R_A` is the Elo rating of team A.
- `R_B` is the Elo rating of team B.
- `E_A` is the expected score of team A.

The ratings are loaded when the Flask application starts.

Individual match simulations do not update the Elo rankings.

### Outcome Probabilities

The initial quantities are calculated as:

```text
prob_a = E_A
prob_b = 1 - prob_a
```

A heuristic draw probability is introduced using:

```text
draw = 0.12 + (1 - abs(prob_a - prob_b)) * 0.18
```

The three quantities are then normalized by dividing each one by their sum.

This produces the final probability distribution for:

- Team A victory.
- Draw.
- Team B victory.

The `/simular` endpoint returns these values through `prob_a`, `prob_empate`, and `prob_b`.

### Stochastic Score Simulation

A match outcome is randomly selected according to the normalized probability distribution.

The absolute Elo rating difference determines a maximum winning margin of one, two, three, or four goals.

For draws, a shared score between zero and three goals is selected using the following weights:

```text
Goals:    [0, 1, 2, 3]
Weights:  [30, 45, 20, 5]
```

For decisive matches, the losing team's score is selected using:

```text
Goals:    [0, 1, 2]
Weights:  [60, 30, 10]
```

The winning team receives an additional integer goal margin between one and the maximum margin determined by the Elo difference.

The random seed is not recorded. Consequently, individual match simulations cannot be reproduced using the Elo ratings alone.

## Data Sources

The operational ranking contains 48 national teams, while the secondary ranking contains 284 teams.

The repository also preserves historical datasets containing:

- International match results.
- Goalscorers.
- Penalty shootouts.
- Former national team names.
- Player records.

The dataset inventory and its consumers are documented in [docs/DATASETS.md](docs/DATASETS.md).

The exact provenance, cutoff dates, and redistribution rights of several historical datasets require further verification. No undocumented data licenses are assumed.

## API Reference

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home page |
| GET | `/predictions` | Match predictor |
| GET | `/methodology` | Technical methodology |
| GET | `/teams` | Canonical national team catalog |
| POST | `/simular` | Outcome probabilities and simulated score |

### Example Request

```bash
curl -X POST http://127.0.0.1:5000/simular \
  -H "Content-Type: application/json" \
  -d '{"equipo_a":"Spain","equipo_b":"Brazil"}'
```

The API validates team selections and rejects invalid requests, including simulations between identical teams.

## Testing

Run the complete automated test suite:

```bash
python -m unittest discover -s tests -v
```

The project currently includes 62 passing automated tests covering:

- Baseline and dataset integrity.
- Probability calculations.
- API contracts and input validation.
- National team catalog.
- Navigation and localization.
- Security.
- Data migration.
- Group simulation.
- Frontend regression checks.

## Cloud Deployment

The application is deployed on Microsoft Azure App Service using GitHub Actions.

The deployment workflow is located at:

`.github/workflows/main_world-cup-predictor.yml`

### Deployment Workflow

```mermaid
flowchart LR
    A[Local Development] --> B[Git Commit]
    B --> C[GitHub]
    C --> D[Pull Request]
    D --> E[Merge to main]
    E --> F[GitHub Actions]
    F --> G[Build and Deployment]
    G --> H[Azure App Service]
```

Changes merged into the `main` branch trigger the configured deployment workflow.

Azure provides the managed application hosting environment, while GitHub Actions handles build and deployment automation.

Deployment requires the corresponding Azure infrastructure and repository authentication configuration.

## Assumptions and Limitations

- The Elo baseline has not undergone a comprehensive retrospective evaluation.
- Draw probabilities and goal distributions are heuristic.
- Predictive accuracy, calibration, and statistical performance metrics have not been evaluated.
- Individual simulated results represent possible outcomes rather than guaranteed predictions.
- Random seeds are not recorded.
- Tournament-wide simulation and the experimental group simulator are not integrated into the web interface.
- Several historical datasets require further provenance and licensing verification.

This application is intended for educational and research purposes.

## Roadmap

Future work may include:

- Retrospective evaluation of the mathematical model.
- Probability calibration and statistical validation.
- Verification of historical dataset provenance and licensing.
- Reproducible simulation experiments.
- Model improvements based on a defined evaluation protocol.
- Further improvements to deployment automation and application performance.

The current functional scope remains focused on Home, Predictor, and Methodology.

## Version History

See [CHANGELOG.md](CHANGELOG.md) for release history, technical improvements, and documented changes.

## License and Acknowledgments

This is an independent educational and research project. It is not affiliated with or endorsed by FIFA.

Local SVG flags are provided by [lipis/flag-icons](https://github.com/lipis/flag-icons) under the MIT License.

The corresponding license is preserved in:

[static/images/flags/LICENSE.flag-icons.txt](static/images/flags/LICENSE.flag-icons.txt)

Historical datasets may be subject to separate licensing and redistribution restrictions.

## Author

**Jonathan Gutiérrez**

Systems and Computer Engineering Student  
Universidad Tecnológica de Panamá (UTP)

[GitHub](https://github.com/jzerotoml)

---

Built with Python, mathematics, and curiosity.
