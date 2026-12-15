import hashlib
import os
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


DATASET_HASHES = {
    "data/baselines/ranking_mundial_2026.csv":
        "c83f76584b52d11077af25fda12ed921e895e2388282926a5ff7781d45eeadd3",
    "data/baselines/ranking_elo_2026.csv":
        "bf63d81fa3d9a11c856415e980155f6048a4b653c7df64ca5d49b23548403ff2",
    "data/processed/jugadores.json":
        "db7fe7d92c3f627e314e4b891758f6d129d04400c53348b6cf2b233157e4bf6c",
    "data/processed/jugadores_con_nacion.json":
        "5ba8fa0c4f6bd65f588c1fd42b5973b8607241b2f63f93ae9467eab9632a3389",
    "data/raw/results.csv":
        "04b24a9197a6bc73659fc4035ca414fcf78b210b93702ebd98d98ddb9abc582c",
    "data/raw/goalscorers.csv":
        "db059aaad64e3001f884261725d26b70f07fcc148d03846dbb136c55d53dd364",
    "data/raw/shootouts.csv":
        "cd66ba9cf02032ef2c5fa93717ade300f0e4161aa1a3d2c5dba5eee989acc9de",
    "data/raw/former_names.csv":
        "2d57f59a3ac13b24c2fcf208ced5a38710529d122da38929838d0980b002677e",
    "data/raw/listajugadores.pdf":
        "ea5184310bf4630adb323bf7c156e3b2a98680e7f81a3e44fdcb1f644c99f2d9",
}


class MigrationTests(unittest.TestCase):
    def test_dataset_contents_remain_byte_identical(self):
        for relative_path, expected_hash in DATASET_HASHES.items():
            with self.subTest(path=relative_path):
                actual = hashlib.sha256(
                    (ROOT / relative_path).read_bytes()
                ).hexdigest()
                self.assertEqual(actual, expected_hash)

    def test_relocated_scripts_import_without_side_effects(self):
        script = (
            "import scripts.predict_match\n"
            "import scripts.diagnose_api\n"
            "import scripts.import_players\n"
        )
        result = subprocess.run(
            [sys.executable, "-c", script],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")

    def test_application_starts_outside_repository_working_directory(self):
        import tempfile

        with tempfile.TemporaryDirectory() as temporary_directory:
            environment = os.environ.copy()
            environment["PYTHONPATH"] = str(ROOT)
            result = subprocess.run(
                [
                    sys.executable,
                    "-c",
                    "from app import app; "
                    "print(app.test_client().get('/teams').status_code)",
                ],
                cwd=temporary_directory,
                env=environment,
                capture_output=True,
                text=True,
                check=False,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "200")


if __name__ == "__main__":
    unittest.main()
