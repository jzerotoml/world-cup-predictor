import itertools
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import call, patch

import simulador_grupos as group_simulator


ROOT = Path(__file__).resolve().parents[1]
DRAW_RESULTS = [(0, 0, "Empate")] * 6
MIXED_RESULTS = [
    (2, 0, "Spain"),
    (1, 1, "Empate"),
    (0, 1, "South Africa"),
    (3, 1, "Mexico"),
    (2, 2, "Empate"),
    (2, 0, "Japan"),
]


class GroupSimulatorTests(unittest.TestCase):
    def run_group(self, results):
        with patch.object(
            group_simulator,
            "simular_goles",
            side_effect=results,
        ) as simulate_match:
            simulation_results = group_simulator.simular_grupo()

        return simulation_results, simulate_match

    def assert_group_invariants(self, results, table):
        teams = group_simulator.grupo_a
        self.assertEqual(len(results), 6)

        fixtures = [
            frozenset((result[0], result[3]))
            for result in results
        ]
        self.assertEqual(len(set(fixtures)), 6)
        self.assertTrue(all(team_a != team_b for team_a, team_b in fixtures))

        appearances = {team: 0 for team in teams}
        for team_a, _, _, team_b in results:
            appearances[team_a] += 1
            appearances[team_b] += 1
        self.assertEqual(appearances, {team: 3 for team in teams})

        total_goals_for = sum(stats["GF"] for stats in table.values())
        total_goals_against = sum(stats["GC"] for stats in table.values())
        self.assertEqual(total_goals_for, total_goals_against)
        self.assertEqual(
            sum(stats["DG"] for stats in table.values()),
            0,
        )
        for stats in table.values():
            self.assertEqual(stats["DG"], stats["GF"] - stats["GC"])

        decisive_matches = sum(
            goals_a != goals_b
            for _, goals_a, goals_b, _ in results
        )
        drawn_matches = len(results) - decisive_matches
        self.assertEqual(
            sum(stats["PTS"] for stats in table.values()),
            3 * decisive_matches + 2 * drawn_matches,
        )

    def test_four_team_group_generates_six_unique_non_self_fixtures(self):
        (results, table, _), simulate_match = self.run_group(MIXED_RESULTS)

        self.assertEqual(len(group_simulator.grupo_a), 4)
        self.assertEqual(simulate_match.call_count, 6)
        self.assert_group_invariants(results, table)

    def test_each_team_plays_exactly_three_matches(self):
        (results, table, _), _ = self.run_group(MIXED_RESULTS)

        self.assertEqual(set(table), set(group_simulator.grupo_a))
        appearances = {team: 0 for team in table}
        for team_a, _, _, team_b in results:
            appearances[team_a] += 1
            appearances[team_b] += 1
        self.assertEqual(set(appearances.values()), {3})

    def test_each_fixture_passes_ratings_and_canonical_team_identifiers(self):
        (_, _, _), simulate_match = self.run_group(MIXED_RESULTS)

        self.assertEqual(
            simulate_match.call_args_list,
            [
                call(
                    group_simulator.elos[team_a],
                    group_simulator.elos[team_b],
                    team_a,
                    team_b,
                )
                for team_a, team_b in itertools.combinations(
                    group_simulator.grupo_a,
                    2,
                )
            ],
        )

    def test_all_draws_award_one_point_to_each_team(self):
        (results, table, standings), _ = self.run_group(DRAW_RESULTS)

        self.assertTrue(all(stats["PTS"] == 3 for stats in table.values()))
        self.assertEqual(
            [team for team, _ in standings],
            group_simulator.grupo_a,
        )
        self.assert_group_invariants(results, table)

    def test_mixed_results_accumulate_points_and_goal_statistics(self):
        (results, table, _), _ = self.run_group(MIXED_RESULTS)

        self.assertEqual(
            table,
            {
                "Spain": {"PTS": 4, "GF": 3, "GC": 2, "DG": 1},
                "Mexico": {"PTS": 4, "GF": 5, "GC": 5, "DG": 0},
                "Japan": {"PTS": 4, "GF": 4, "GC": 4, "DG": 0},
                "South Africa": {"PTS": 4, "GF": 3, "GC": 4, "DG": -1},
            },
        )
        self.assert_group_invariants(results, table)

    def test_standings_keep_existing_points_goal_difference_goals_for_order(self):
        (_, _, standings), _ = self.run_group(MIXED_RESULTS)

        self.assertEqual(
            [team for team, _ in standings],
            ["Spain", "Mexico", "Japan", "South Africa"],
        )

    def test_complete_ties_preserve_original_group_order(self):
        (_, _, standings), _ = self.run_group(DRAW_RESULTS)

        self.assertEqual(
            [team for team, _ in standings],
            group_simulator.grupo_a,
        )

    def test_import_does_not_run_simulation_or_print_to_terminal(self):
        import_script = (
            "import simulador\n"
            "def unexpected_match(*args):\n"
            "    raise AssertionError('import triggered a match')\n"
            "simulador.simular_goles = unexpected_match\n"
            "import simulador_grupos\n"
        )
        result = subprocess.run(
            [sys.executable, "-c", import_script],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertEqual(result.stderr, "")


if __name__ == "__main__":
    unittest.main()
