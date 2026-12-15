import unittest
from unittest.mock import patch

import app as api
from simulador import calcular_probabilidades


class ProbabilityCalculationTests(unittest.TestCase):
    def test_probabilities_are_bounded_and_normalized(self):
        for elo_a, elo_b in ((1000, 1000), (1800, 1500), (1200, 2100)):
            with self.subTest(elo_a=elo_a, elo_b=elo_b):
                probabilities = calcular_probabilidades(elo_a, elo_b)

                self.assertTrue(
                    all(0 <= probability <= 1 for probability in probabilities)
                )
                self.assertAlmostEqual(sum(probabilities), 1.0)

    def test_equal_elo_ratings_produce_equal_team_win_probabilities(self):
        prob_a, _, prob_b = calcular_probabilidades(1800, 1800)

        self.assertAlmostEqual(prob_a, prob_b)

    def test_higher_elo_rating_produces_higher_win_probability(self):
        prob_a, _, prob_b = calcular_probabilidades(1900, 1700)

        self.assertGreater(prob_a, prob_b)


class SimulationApiProbabilityTests(unittest.TestCase):
    def setUp(self):
        api.app.config["TESTING"] = True
        self.client = api.app.test_client()

    def test_response_maps_distinct_probabilities_to_correct_fields(self):
        with (
            patch(
                "app.calcular_probabilidades",
                return_value=(0.17, 0.29, 0.54),
            ),
            patch("app.simular_goles", return_value=(2, 1, "Spain")),
        ):
            response = self.client.post(
                "/simular",
                json={"equipo_a": "Spain", "equipo_b": "Brazil"},
            )

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertEqual(payload["prob_a"], 0.17)
        self.assertEqual(payload["prob_empate"], 0.29)
        self.assertEqual(payload["prob_b"], 0.54)
        self.assertEqual(
            set(payload),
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

    def test_response_probabilities_are_bounded_and_normalized(self):
        with patch("app.simular_goles", return_value=(1, 0, "Spain")):
            response = self.client.post(
                "/simular",
                json={"equipo_a": "Spain", "equipo_b": "Brazil"},
            )

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        probabilities = (
            payload["prob_a"],
            payload["prob_empate"],
            payload["prob_b"],
        )
        self.assertTrue(
            all(0 <= probability <= 1 for probability in probabilities)
        )
        self.assertAlmostEqual(sum(probabilities), 1.0)


if __name__ == "__main__":
    unittest.main()
