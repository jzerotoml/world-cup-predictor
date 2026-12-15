import csv
import hashlib
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RANKINGS = {
    "data/baselines/ranking_mundial_2026.csv": {
        "sha256": "c83f76584b52d11077af25fda12ed921e895e2388282926a5ff7781d45eeadd3",
        "teams": 48,
    },
    "data/baselines/ranking_elo_2026.csv": {
        "sha256": "bf63d81fa3d9a11c856415e980155f6048a4b653c7df64ca5d49b23548403ff2",
        "teams": 284,
    },
}


class RankingIntegrityTests(unittest.TestCase):
    def test_ranking_files_match_documented_hashes_and_structure(self):
        for relative_path, expected in RANKINGS.items():
            with self.subTest(path=relative_path):
                path = ROOT / relative_path
                contents = path.read_bytes()

                self.assertEqual(
                    hashlib.sha256(contents).hexdigest(),
                    expected["sha256"],
                )
                self.assertTrue(contents.startswith(b"\xef\xbb\xbf"))

                rows = list(
                    csv.reader(contents.decode("utf-8-sig").splitlines())
                )
                self.assertEqual(rows[0], ["team", "elo"])
                self.assertEqual(len(rows) - 1, expected["teams"])
                self.assertTrue(all(len(row) == 2 for row in rows))
                teams = [row[0] for row in rows[1:]]
                self.assertTrue(all(team.strip() for team in teams))
                self.assertEqual(len(teams), len(set(teams)))
                elos = [float(row[1]) for row in rows[1:]]
                self.assertTrue(all(a >= b for a, b in zip(elos, elos[1:])))

    def test_main_refuses_overwrite_before_importing_dependencies(self):
        baseline_path = ROOT / "data" / "baselines" / "ranking_mundial_2026.csv"
        original_hash = hashlib.sha256(baseline_path.read_bytes()).hexdigest()

        result = subprocess.run(
            [sys.executable, "-S", str(ROOT / "scripts" / "generate_ranking.py")],
            cwd=ROOT,
            env={},
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Refusing to overwrite protected operational baseline", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(
            hashlib.sha256(baseline_path.read_bytes()).hexdigest(),
            original_hash,
        )


if __name__ == "__main__":
    unittest.main()
