import math
import unittest
from pathlib import Path
from unittest.mock import patch

import app as api
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]


class TeamCatalogTests(unittest.TestCase):
    def setUp(self):
        api.app.config["TESTING"] = True
        self.client = api.app.test_client()

    def test_team_discovery_returns_json_with_documented_contract(self):
        response = self.client.get("/teams")

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.is_json)
        self.assertEqual(set(response.get_json()), {"teams"})
        self.assertIsInstance(response.get_json()["teams"], list)

    def test_returns_all_48_eligible_teams_from_active_ranking(self):
        response = self.client.get("/teams")
        teams = response.get_json()["teams"]
        expected = []

        for _, row in api.ranking.iterrows():
            try:
                elo = float(row["elo"])
            except (OverflowError, TypeError, ValueError):
                continue
            if (
                isinstance(row["team"], str)
                and row["team"].strip()
                and math.isfinite(elo)
            ):
                expected.append(row["team"])

        self.assertEqual(len(expected), 48)
        self.assertEqual(teams, sorted(expected, key=lambda team: (team.casefold(), team)))

    def test_team_identifiers_are_unique_and_ivory_coast_is_canonical(self):
        teams = self.client.get("/teams").get_json()["teams"]

        self.assertEqual(len(teams), len(set(teams)))
        self.assertEqual(len({team.casefold() for team in teams}), len(teams))
        self.assertIn("Ivory Coast", teams)
        self.assertNotIn("Ivory", teams)

    def test_only_finite_ratings_are_returned_and_duplicates_are_removed(self):
        ranking = api.ranking.copy()
        ranking["elo"] = ranking["elo"].astype(object)
        ranking.loc[0, "elo"] = float("nan")
        ranking.loc[1, "elo"] = float("inf")
        ranking.loc[2, "elo"] = "invalid"
        ranking = pd.concat(
            [
                ranking,
                ranking.iloc[[3]].assign(team=ranking.iloc[3]["team"].swapcase()),
            ],
            ignore_index=True,
        )

        with patch.object(api, "ranking", ranking):
            teams = self.client.get("/teams").get_json()["teams"]

        self.assertNotIn(ranking.iloc[0]["team"], teams)
        self.assertNotIn(ranking.iloc[1]["team"], teams)
        self.assertNotIn(ranking.iloc[2]["team"], teams)
        self.assertEqual(len(teams), len({team.casefold() for team in teams}))

    def test_response_order_is_deterministic(self):
        first = self.client.get("/teams").get_json()
        second = self.client.get("/teams").get_json()

        self.assertEqual(first, second)

    def test_every_returned_team_is_recognized_by_prediction_backend(self):
        teams = self.client.get("/teams").get_json()["teams"]

        for team in teams:
            with self.subTest(team=team):
                self.assertIsNotNone(api.obtener_elo(team))

    def test_endpoint_uses_preloaded_operational_ranking(self):
        with patch.object(
            api.pd,
            "read_csv",
            side_effect=AssertionError("unexpected CSV reload"),
        ):
            response = self.client.get("/teams")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.get_json()["teams"]), 48)

    def test_frontend_populates_both_selectors_from_same_endpoint(self):
        script = (ROOT / "static" / "script.js").read_text(encoding="utf-8")
        response = self.client.get("/predictions")
        rendered_template = response.get_data(as_text=True)

        self.assertIn("document.body.dataset.teamsUrl", script)
        self.assertIn('data-teams-url="/teams"', rendered_template)
        self.assertIn('document.getElementById("teamA")', script)
        self.assertIn('document.getElementById("teamB")', script)
        self.assertIn("for (const selector of [teamA, teamB])", script)
        self.assertIn('id="teamA" disabled', rendered_template)
        self.assertIn('id="teamB" disabled', rendered_template)
        self.assertIn('id="predictButton"', rendered_template)
        self.assertNotIn('"Ivory"', script)
        self.assertNotIn("const teams = [", script)


if __name__ == "__main__":
    unittest.main()
