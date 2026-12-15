# Dataset Inventory

## Dataset locations

Protected Elo baselines are stored in `data/baselines/`:

- `ranking_mundial_2026.csv`: 48 operational teams, fields `team` and `elo`.
- `ranking_elo_2026.csv`: 284 experimental teams, fields `team` and `elo`.

Historical data is stored in `data/raw/`:

- `results.csv`: 49,365 match records from the international football history
  dataset. Fields include date, home team, away team, scores, tournament,
  city, country, and neutral status.
- `goalscorers.csv`: 47,601 scorer records. Fields include date, teams,
  scorer, minute, own-goal status, and penalty status.
- `shootouts.csv`: 678 penalty shootout records.
- `former_names.csv`: 36 former/current national team name mappings.
- `listajugadores.pdf`: source PDF for player squad lists.

Processed player datasets are stored in `data/processed/`:

- `jugadores.json`: 1,248 base player records.
- `jugadores_con_nacion.json`: 1,248 enriched player records with an added
  `NACION` field.

## Known consumers

The operational Elo baseline is consumed by `app.py`,
`simulador_grupos.py`, and `scripts/predict_match.py`.

`scripts/import_players.py` consumes `data/processed/jugadores_con_nacion.json`
and is an optional PostgreSQL ingestion utility.

No current application consumer was found for the secondary ranking or the
historical CSV datasets.

## Provenance and licensing

The exact generation run and source snapshot for both Elo rankings are not
documented. Neither ranking has a verified generation timestamp or cutoff.

The provenance of the historical datasets and player JSON/PDF files is not
documented in the repository. Redistribution rights and licenses are unknown
and must not be assumed.

## Dataset relationships

`jugadores_con_nacion.json` is an enriched version of `jugadores.json`: both
contain 1,248 corresponding records, and the enriched file adds the `NACION`
field to every record. Neither file has been cleaned or normalized.
