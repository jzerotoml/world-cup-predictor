import re
import unittest
from pathlib import Path

import app as api


ROOT = Path(__file__).resolve().parents[1]

EXPECTED_TEAM_NAMES = {
    "Spain": "España",
    "France": "Francia",
    "Portugal": "Portugal",
    "Argentina": "Argentina",
    "Brazil": "Brasil",
    "England": "Inglaterra",
    "Ecuador": "Ecuador",
    "Netherlands": "Países Bajos",
    "Colombia": "Colombia",
    "Croatia": "Croacia",
    "Germany": "Alemania",
    "Morocco": "Marruecos",
    "South Korea": "Corea del Sur",
    "Mexico": "México",
    "Algeria": "Argelia",
    "Belgium": "Bélgica",
    "Japan": "Japón",
    "Switzerland": "Suiza",
    "Uruguay": "Uruguay",
    "Ivory Coast": "Costa de Marfil",
    "Austria": "Austria",
    "Egypt": "Egipto",
    "Paraguay": "Paraguay",
    "Senegal": "Senegal",
    "Turkey": "Turquía",
    "Australia": "Australia",
    "Canada": "Canadá",
    "Cape Verde": "Cabo Verde",
    "Norway": "Noruega",
    "Tunisia": "Túnez",
    "South Africa": "Sudáfrica",
    "United States": "Estados Unidos",
    "Scotland": "Escocia",
    "New Zealand": "Nueva Zelanda",
    "Saudi Arabia": "Arabia Saudita",
    "Curaçao": "Curazao",
    "Iran": "Irán",
    "Iraq": "Irak",
    "Bosnia and Herzegovina": "Bosnia y Herzegovina",
    "Uzbekistan": "Uzbekistán",
    "Sweden": "Suecia",
    "Panama": "Panamá",
    "Jordan": "Jordania",
    "Ghana": "Ghana",
    "DR Congo": "República Democrática del Congo",
    "Qatar": "Catar",
    "Czech Republic": "República Checa",
    "Haiti": "Haití",
}


class LocalizationTests(unittest.TestCase):
    def setUp(self):
        api.app.config["TESTING"] = True
        self.client = api.app.test_client()

    def test_html_documents_declare_spanish(self):
        for path in ("/", "/predictions", "/methodology"):
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                self.assertIn('<html lang="es">', response.get_data(as_text=True))

    def test_operational_pages_have_spanish_labels(self):
        landing = self.client.get("/").get_data(as_text=True)
        predictions = self.client.get("/predictions").get_data(as_text=True)

        for text in (
            "Copa Mundial de la FIFA",
            "Simulación de partidos",
            "Modelo de clasificación Elo",
            "Probabilidades de resultados",
            "Metodología y transparencia",
        ):
            self.assertIn(text, landing)

        for text in (
            "Predictor de la Copa Mundial",
            "Selecciona las selecciones",
            "Selecciona la selección 1",
            "Selecciona la selección 2",
            "Simular partido",
        ):
            self.assertIn(text, predictions)

    def test_all_operational_team_names_have_spanish_labels(self):
        script = (ROOT / "static" / "script.js").read_text(encoding="utf-8")
        teams = self.client.get("/teams").get_json()["teams"]

        self.assertEqual(len(teams), 48)
        self.assertEqual(set(teams), set(EXPECTED_TEAM_NAMES))
        for canonical, display_name in EXPECTED_TEAM_NAMES.items():
            with self.subTest(team=canonical):
                self.assertIn(f'"{canonical}": "{display_name}"', script)

    def test_canonical_team_identifiers_remain_available(self):
        script = (ROOT / "static" / "script.js").read_text(encoding="utf-8")
        teams = self.client.get("/teams").get_json()["teams"]

        self.assertIn("Ivory Coast", teams)
        self.assertIn('option.value = team.canonicalName', script)
        self.assertIn('option.textContent = team.displayName', script)
        self.assertNotIn("option.value = team.displayName", script)

    def test_dynamic_catalog_and_prediction_contracts_remain(self):
        catalog = self.client.get("/teams")
        self.assertEqual(catalog.status_code, 200)
        self.assertEqual(set(catalog.get_json()), {"teams"})

        predictions = self.client.get("/predictions").get_data(as_text=True)
        script = (ROOT / "static" / "script.js").read_text(encoding="utf-8")
        self.assertIn('data-teams-url="/teams"', predictions)
        self.assertIn('data-simulate-url="/simular"', predictions)
        self.assertIn("JSON.stringify", script)
        self.assertIn("equipo_a", script)
        self.assertIn("equipo_b", script)

    def test_error_messages_are_spanish_and_have_fallbacks(self):
        script = (ROOT / "static" / "script.js").read_text(encoding="utf-8")
        for text in (
            "Debes seleccionar las dos selecciones.",
            "Selecciona dos selecciones diferentes.",
            "Una de las selecciones no está disponible.",
            "Error de red al solicitar la simulación.",
            "El servidor respondió con datos inesperados.",
            "No fue posible completar la simulación.",
            "Inténtalo de nuevo.",
        ):
            self.assertIn(text, script)

        self.assertIn("apiErrorMessages[code]", script)
        self.assertIn("No fue posible simular el partido.", script)

    def test_unknown_localization_key_uses_safe_fallback(self):
        script = (ROOT / "static" / "script.js").read_text(encoding="utf-8")
        self.assertIn("teamDisplayNames[team] || team", script)
        self.assertIn('apiErrorMessages[code] ||', script)

    def test_accented_content_is_utf8_compatible(self):
        script = (ROOT / "static" / "script.js").read_text(encoding="utf-8")
        landing = (ROOT / "templates" / "index.html").read_text(encoding="utf-8")
        predictions = (ROOT / "templates" / "predictions.html").read_text(
            encoding="utf-8"
        )
        shared_templates = "\n".join(
            path.read_text(encoding="utf-8")
            for path in (
                ROOT / "templates" / "base.html",
                ROOT / "templates" / "components" / "footer.html",
            )
        )
        for text in ("España", "México", "Inglaterra", "Análisis", "selección"):
            self.assertTrue(
                text in script
                or text in landing
                or text in predictions
                or text in shared_templates
            )

    def test_dynamic_content_uses_safe_dom_manipulation(self):
        script = (ROOT / "static" / "script.js").read_text(encoding="utf-8")
        for unsafe_sink in (
            "innerHTML",
            "outerHTML",
            "insertAdjacentHTML",
            "document.write",
        ):
            self.assertNotIn(unsafe_sink, script)
        self.assertIn("textContent", script)
        self.assertIn("createElement", script)
        self.assertIn("replaceChildren", script)
        self.assertIn("appendChild", script)

    def test_navigation_remains_functional(self):
        for path in ("/", "/predictions", "/methodology", "/teams"):
            with self.subTest(path=path):
                self.assertEqual(self.client.get(path).status_code, 200)


if __name__ == "__main__":
    unittest.main()
