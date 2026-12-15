# Legacy Elo Baseline

## Dataset inventory

| Role | File | Teams (data rows) | Columns | SHA-256 |
| --- | --- | ---: | --- | --- |
| Operational legacy baseline | `data/baselines/ranking_mundial_2026.csv` | 48 | `team`, `elo` | `c83f76584b52d11077af25fda12ed921e895e2388282926a5ff7781d45eeadd3` |
| Experimental, unverified ranking | `data/baselines/ranking_elo_2026.csv` | 284 | `team`, `elo` | `bf63d81fa3d9a11c856415e980155f6048a4b653c7df64ca5d49b23548403ff2` |

Both files are comma-delimited CSV, UTF-8 with a byte-order mark, and LF line endings. Each has exactly two columns; team names are nonblank and unique, Elo values are numeric, and rows are sorted by descending Elo. Hashes cover the complete original file bytes, including the encoding marker and line endings.

The 48-team `data/baselines/ranking_mundial_2026.csv` is the project’s designated operational legacy baseline. `app.py`, `scripts/predict_match.py`, and `simulador_grupos.py` load this file. `simulador.py` receives Elo values from those consumers. `scripts/generate_ranking.py` contains a ranking generator that targets this same file, and refuses to run when that protected output already exists.

The 284-team `data/baselines/ranking_elo_2026.csv` is preserved as an experimental artifact. No in-repository consumer or generator for this path was found. Its origin and intended use have not been verified.

## Known provenance and methodology

The exact generation run, source database snapshot, source-data provenance, and as-of date of either checked-in CSV are not recorded. In particular, the `2026` filename does not establish a temporal cutoff.

The current generator in `scripts/generate_ranking.py` describes a potential lineage for the operational ranking: it selects database matches dated from `2018-01-01`, limits them to a configured set of international tournaments and teams present in the `equipos` table, orders them by date, and initializes each observed team at 1500 Elo. It updates ratings sequentially using expected Elo scores and tournament-specific K values, multiplying K by `1 + 0.10 * goal_difference`; it does not apply a home-field adjustment. This source code does not prove that the checked-in ranking was produced by that exact run or dataset.

The existing simulation derives win probabilities from Elo differences, adds and normalizes a draw probability, then samples outcomes and goals stochastically. Goal ranges depend on rating difference. No simulation or Elo methodology has been changed for this baseline-preservation task.

## Reproducibility limitations

- The historical database contents and exact input rows used to produce the baseline are unavailable as a versioned snapshot.
- Neither ranking has a verified generation timestamp or cutoff; the temporal coverage and source of the 284-team artifact are unknown.
- The database query and ranking generator are not a self-contained offline reproduction process. Re-running `scripts/generate_ranking.py` requires database configuration and data, and the script blocks if the protected output exists.
- Match simulation uses random draws without recording a seed, so individual simulated results are not reproducible from Elo values alone.

## Integrity verification

Run the offline integrity and overwrite-safeguard checks from the repository root:

```sh
python -m unittest discover -s tests -v
```

The test uses only Python’s standard library. It checks both full-file SHA-256 hashes and CSV structure, and invokes `scripts/generate_ranking.py` in isolated mode with an empty environment to verify that the existing baseline is refused before third-party imports, environment loading, or database setup.
