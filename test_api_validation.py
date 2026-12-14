import unittest
from unittest.mock import patch

import app as api


class ApiValidationTests(unittest.TestCase):
    def setUp(self):
        api.app.config["TESTING"] = True
        self.client = api.app.test_client()

    def assert_rejected(self, request_args, code, status=400):
        with (
            patch("app.calcular_probabilidades") as probabilities,
            patch("app.simular_goles") as goals,
        ):
            response = self.client.post("/simular", **request_args)

        self.assertEqual(response.status_code, status)
        payload = response.get_json()
        self.assertEqual(
            set(payload),
            {"error"},
        )
        self.assertEqual(
            set(payload["error"]),
            {"code", "message"},
        )
        self.assertEqual(payload["error"]["code"], code)
        self.assertIsInstance(payload["error"]["message"], str)
        self.assertTrue(payload["error"]["message"])
        probabilities.assert_not_called()
        goals.assert_not_called()

    def test_valid_request_preserves_success_response(self):
        with (
            patch(
                "app.calcular_probabilidades",
                return_value=(0.2, 0.3, 0.5),
            ) as probabilities,
            patch(
                "app.simular_goles",
                return_value=(2, 1, "Spain"),
            ) as goals,
        ):
            response = self.client.post(
                "/simular",
                json={"equipo_a": "Spain", "equipo_b": "Brazil"},
            )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            set(response.get_json()),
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
        probabilities.assert_called_once()
        goals.assert_called_once()

    def test_request_validation_rejects_invalid_inputs_before_simulation(self):
        invalid_requests = (
            ("missing body", {}, "MISSING_BODY", 400),
            (
                "malformed JSON",
                {"data": "{", "content_type": "application/json"},
                "INVALID_JSON",
                400,
            ),
            (
                "unsupported content type",
                {
                    "data": '{"equipo_a":"Spain","equipo_b":"Brazil"}',
                    "content_type": "text/plain",
                },
                "UNSUPPORTED_MEDIA_TYPE",
                415,
            ),
            (
                "non-object JSON",
                {"json": ["Spain", "Brazil"]},
                "INVALID_JSON_PAYLOAD",
                400,
            ),
            (
                "missing team A",
                {"json": {"equipo_b": "Brazil"}},
                "MISSING_TEAM",
                400,
            ),
            (
                "missing team B",
                {"json": {"equipo_a": "Spain"}},
                "MISSING_TEAM",
                400,
            ),
            (
                "null team A",
                {"json": {"equipo_a": None, "equipo_b": "Brazil"}},
                "NULL_TEAM",
                400,
            ),
            (
                "null team B",
                {"json": {"equipo_a": "Spain", "equipo_b": None}},
                "NULL_TEAM",
                400,
            ),
            (
                "non-string team A",
                {"json": {"equipo_a": 1, "equipo_b": "Brazil"}},
                "INVALID_TEAM_TYPE",
                400,
            ),
            (
                "non-string team B",
                {"json": {"equipo_a": "Spain", "equipo_b": ["Brazil"]}},
                "INVALID_TEAM_TYPE",
                400,
            ),
            (
                "empty team A",
                {"json": {"equipo_a": "", "equipo_b": "Brazil"}},
                "EMPTY_TEAM",
                400,
            ),
            (
                "empty team B",
                {"json": {"equipo_a": "Spain", "equipo_b": ""}},
                "EMPTY_TEAM",
                400,
            ),
            (
                "whitespace-only team A",
                {"json": {"equipo_a": " \t ", "equipo_b": "Brazil"}},
                "EMPTY_TEAM",
                400,
            ),
            (
                "whitespace-only team B",
                {"json": {"equipo_a": "Spain", "equipo_b": "\n"}},
                "EMPTY_TEAM",
                400,
            ),
            (
                "unknown team A",
                {"json": {"equipo_a": "Atlantis", "equipo_b": "Brazil"}},
                "UNKNOWN_TEAM",
                400,
            ),
            (
                "unknown team B",
                {"json": {"equipo_a": "Spain", "equipo_b": "Atlantis"}},
                "UNKNOWN_TEAM",
                400,
            ),
            (
                "identical teams",
                {"json": {"equipo_a": "Spain", "equipo_b": "Spain"}},
                "SAME_TEAM",
                400,
            ),
        )

        for description, request_args, code, status in invalid_requests:
            with self.subTest(case=description):
                self.assert_rejected(request_args, code, status)

    def test_team_without_finite_elo_rating_is_rejected(self):
        ranking = api.ranking.copy()
        ranking.loc[ranking["team"] == "Spain", "elo"] = float("nan")

        with patch.object(api, "ranking", ranking):
            self.assert_rejected(
                {
                    "json": {
                        "equipo_a": "Spain",
                        "equipo_b": "Brazil",
                    }
                },
                "INVALID_TEAM_RATING",
            )

    def test_identical_team_match_is_case_insensitive(self):
        self.assert_rejected(
            {"json": {"equipo_a": "Spain", "equipo_b": "spain"}},
            "SAME_TEAM",
        )


if __name__ == "__main__":
    unittest.main()
