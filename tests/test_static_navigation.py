import unittest
import re
from html.parser import HTMLParser
from pathlib import Path
from unittest.mock import patch
from urllib.parse import urlparse

import app as api


ROOT = Path(__file__).resolve().parents[1]


class ResourceParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.resources = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "link" and "stylesheet" in attributes.get("rel", "").split():
            self.resources.append(attributes.get("href"))
        elif tag in {"script", "img"}:
            self.resources.append(attributes.get("src"))
        elif tag == "source":
            self.resources.append(attributes.get("src"))

        if tag == "a":
            self.links.append(attributes.get("href"))


class StaticNavigationTests(unittest.TestCase):
    def setUp(self):
        api.app.config["TESTING"] = True
        self.client = api.app.test_client()

    def parse_page(self, path):
        response = self.client.get(path)
        self.assertEqual(response.status_code, 200)
        parser = ResourceParser()
        parser.feed(response.get_data(as_text=True))
        return response, parser

    def test_landing_and_prediction_pages_render(self):
        self.assertEqual(self.client.get("/").status_code, 200)
        self.assertEqual(self.client.get("/predictions").status_code, 200)
        self.assertEqual(self.client.get("/methodology").status_code, 200)

    def test_local_resources_referenced_by_pages_are_accessible(self):
        for page in ("/", "/predictions", "/methodology"):
            with self.subTest(page=page):
                _, parser = self.parse_page(page)
                self.assertTrue(parser.resources)
                for resource_url in parser.resources:
                    with self.subTest(resource=resource_url):
                        self.assertTrue(resource_url)
                        self.assertTrue(resource_url.startswith("/static/"))
                        request_options = {}
                        if resource_url.endswith(".mp4"):
                            request_options["headers"] = {"Range": "bytes=0-0"}
                        response = self.client.get(resource_url, **request_options)
                        try:
                            self.assertIn(response.status_code, (200, 206))
                            if resource_url.endswith(".mp4"):
                                self.assertEqual(len(response.data), 1)
                        finally:
                            response.close()

    def test_css_local_url_references_resolve(self):
        css_path = ROOT / "static" / "css" / "styles.css"
        css = css_path.read_text(encoding="utf-8")
        for reference in re.findall(r"url\((['\"]?)(.*?)\1\)", css):
            target = reference[1].strip()
            if not target or target.startswith(("data:", "http:", "https:")):
                continue
            static_path = (css_path.parent / target).resolve()
            self.assertTrue(static_path.is_relative_to(ROOT / "static"))
            self.assertTrue(static_path.is_file(), target)

    def test_operational_navigation_links_resolve(self):
        for page in ("/", "/predictions", "/methodology"):
            with self.subTest(page=page):
                _, parser = self.parse_page(page)
                self.assertTrue(parser.links)
                for href in parser.links:
                    if not href or href.startswith(("#", "mailto:", "http:", "https:")):
                        continue
                    target = urlparse(href).path
                    self.assertIn(
                        target,
                        {rule.rule for rule in api.app.url_map.iter_rules()},
                    )
                    self.assertEqual(self.client.get(target).status_code, 200)

    def test_navigation_matches_v1_scope_and_marks_methodology_pending(self):
        for page in ("/", "/predictions", "/methodology"):
            html = self.client.get(page).get_data(as_text=True)
            with self.subTest(page=page):
                self.assertIn(">Inicio<", html)
                self.assertIn(">Predictor<", html)
                self.assertIn('href="/methodology"', html)
                self.assertIn("Metodología", html)
                self.assertNotIn(">Ranking Elo<", html)
                self.assertNotIn(">Calendario<", html)
                self.assertNotIn(">Sedes<", html)

    def test_shared_navigation_has_mobile_accessibility_contract(self):
        html = self.client.get("/").get_data(as_text=True)
        script = (ROOT / "static" / "script.js").read_text(encoding="utf-8")
        self.assertIn('aria-controls="site-navigation"', html)
        self.assertIn('aria-expanded="false"', html)
        self.assertIn('aria-current="page"', html)
        self.assertIn("initializeNavigation", script)
        self.assertIn("event.key === \"Escape\"", script)
        self.assertIn("tabIndex", script)

    def test_methodology_page_renders_semantic_sections_and_active_navigation(self):
        response = self.client.get("/methodology")
        html = response.get_data(as_text=True)
        self.assertIn('aria-current="page"', html)
        for heading in (
            "Objetivo del predictor",
            "Fuentes y preparación de datos",
            "Sistema de clasificación Elo",
            "Modelo matemático de simulación",
            "Cálculo de probabilidades",
            "Supuestos y limitaciones",
        ):
            self.assertIn(heading, html)
        self.assertIn('rel="stylesheet"', html)
        self.assertIn("methodology.css", html)

    def test_rendered_pages_do_not_reference_obsolete_paths(self):
        obsolete_references = (
            "href=\"styles.css\"",
            "src=\"styles.css\"",
            "href=\"index.html\"",
            "href=\"predictions.html\"",
            "src=\"fifa-world-cup-2026-logo-footylogos.png\"",
            "src=\"videos/video1.mp4\"",
            "/static/team.js",
        )
        for page in ("/", "/predictions"):
            html = self.client.get(page).get_data(as_text=True)
            for reference in obsolete_references:
                with self.subTest(page=page, reference=reference):
                    self.assertNotIn(reference, html)

    def test_frontend_uses_flask_urls_without_hardcoded_server_addresses(self):
        html = self.client.get("/predictions").get_data(as_text=True)
        script = (ROOT / "static" / "script.js").read_text(encoding="utf-8")

        self.assertIn('data-teams-url="/teams"', html)
        self.assertIn('data-simulate-url="/simular"', html)
        self.assertIn("document.body.dataset.teamsUrl", script)
        self.assertIn("document.body.dataset.simulateUrl", script)
        self.assertNotRegex(script, r"https?://")
        self.assertNotIn("localhost", script.lower())
        self.assertNotIn("127.0.0.1", script)
        self.assertNotIn(":5500", script)

    def test_team_catalog_and_prediction_api_remain_functional(self):
        catalog_response = self.client.get("/teams")
        self.assertEqual(catalog_response.status_code, 200)
        teams = catalog_response.get_json()["teams"]
        self.assertEqual(len(teams), 48)
        self.assertIn("Ivory Coast", teams)

        with (
            patch("app.calcular_probabilidades", return_value=(0.2, 0.3, 0.5)),
            patch("app.simular_goles", return_value=(2, 1, "Spain")),
        ):
            prediction_response = self.client.post(
                "/simular",
                json={"equipo_a": "Spain", "equipo_b": "Brazil"},
            )

        self.assertEqual(prediction_response.status_code, 200)
        self.assertEqual(
            set(prediction_response.get_json()),
            {
                "equipo_a",
                "equipo_b",
                "prob_a",
                "prob_empate",
                "prob_b",
                "goles_a",
                "goles_b",
                "resultado",
            },
        )

    def test_unfinished_team_details_template_is_not_registered_as_a_route(self):
        self.assertNotIn(
            "/teams/details",
            {rule.rule for rule in api.app.url_map.iter_rules()},
        )
        template = (ROOT / "templates" / "teams.html").read_text(encoding="utf-8")
        self.assertIn("Detalles de selecciones no disponibles", template)
        self.assertNotIn("team.js", template)


if __name__ == "__main__":
    unittest.main()
