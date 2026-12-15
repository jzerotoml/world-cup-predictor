import hashlib
import os
import unittest
from pathlib import Path
from unittest.mock import patch

import app as api


ROOT = Path(__file__).resolve().parents[1]


class SecurityConfigurationTests(unittest.TestCase):
    def setUp(self):
        api.app.config["TESTING"] = True
        self.client = api.app.test_client()

    def test_debug_mode_is_disabled_by_default(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertFalse(api.parse_boolean_env(os.getenv("FLASK_DEBUG")))

    def test_debug_mode_requires_explicit_activation(self):
        true_values = ("1", "true", "TRUE", "yes", "on")
        false_values = ("0", "false", "FALSE", "no", "off", "")

        for value in true_values:
            with self.subTest(value=value):
                self.assertTrue(api.parse_boolean_env(value))

        for value in false_values:
            with self.subTest(value=value):
                self.assertFalse(api.parse_boolean_env(value))

    def test_false_like_configuration_values_do_not_enable_debug_mode(self):
        for value in ("false", "0", "no", "off", "False"):
            with self.subTest(value=value):
                with patch.dict(os.environ, {"FLASK_DEBUG": value}, clear=True):
                    self.assertFalse(
                        api.parse_boolean_env(os.getenv("FLASK_DEBUG"))
                    )

    def test_existing_routes_remain_operational(self):
        self.assertEqual(self.client.get("/").status_code, 200)
        self.assertEqual(self.client.get("/predictions").status_code, 200)
        self.assertEqual(self.client.get("/teams").status_code, 200)

    def test_same_origin_api_functionality_remains_operational(self):
        response = self.client.post(
            "/simular",
            json={"equipo_a": "Spain", "equipo_b": "Brazil"},
        )
        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertIn("equipo_a", payload)
        self.assertIn("prob_a", payload)

    def test_untrusted_origins_do_not_receive_cors_permissions(self):
        response = self.client.post(
            "/simular",
            headers={"Origin": "https://untrusted.example"},
            json={"equipo_a": "Spain", "equipo_b": "Brazil"},
        )
        self.assertIsNone(response.headers.get("Access-Control-Allow-Origin"))

    def test_sensitive_repository_files_are_not_exposed_over_http(self):
        protected_paths = (
            "/.env",
            "/.git/config",
            "/app.py",
            "/requirements.txt",
            "/data/baselines/ranking_mundial_2026.csv",
            "/data/baselines/ranking_elo_2026.csv",
            "/.env.example",
        )
        for path in protected_paths:
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertIn(response.status_code, (404, 405))

    def test_structured_api_validation_errors_remain_compatible(self):
        response = self.client.post("/simular", json={})
        self.assertEqual(response.status_code, 400)
        payload = response.get_json()
        self.assertEqual(
            set(payload),
            {"error"},
        )
        self.assertEqual(
            set(payload["error"]),
            {"code", "message"},
        )
        self.assertEqual(payload["error"]["code"], "MISSING_TEAM")

    def test_dynamic_frontend_content_uses_safe_dom_manipulation(self):
        script = (ROOT / "static" / "script.js").read_text(encoding="utf-8")
        for unsafe_sink in (
            "innerHTML",
            "outerHTML",
            "insertAdjacentHTML",
            "document.write",
        ):
            with self.subTest(unsafe_sink=unsafe_sink):
                self.assertNotIn(unsafe_sink, script)
        self.assertIn("textContent", script)
        self.assertIn("document.createElement", script)

    def test_security_headers_are_present_and_compatible(self):
        response = self.client.get("/")
        self.assertEqual(response.headers["X-Content-Type-Options"], "nosniff")
        self.assertEqual(response.headers["Referrer-Policy"], "no-referrer")
        self.assertEqual(response.headers["X-Frame-Options"], "DENY")

    def test_protected_ranking_hashes_remain_unchanged(self):
        expected_hashes = {
            "data/baselines/ranking_mundial_2026.csv":
                "c83f76584b52d11077af25fda12ed921e895e2388282926a5ff7781d45eeadd3",
            "data/baselines/ranking_elo_2026.csv":
                "bf63d81fa3d9a11c856415e980155f6048a4b653c7df64ca5d49b23548403ff2",
        }
        for relative_path, expected_hash in expected_hashes.items():
            with self.subTest(relative_path=relative_path):
                data = (ROOT / relative_path).read_bytes()
                self.assertEqual(
                    hashlib.sha256(data).hexdigest(),
                    expected_hash,
                )


if __name__ == "__main__":
    unittest.main()
