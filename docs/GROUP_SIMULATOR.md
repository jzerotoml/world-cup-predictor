# Experimental Group Simulator

`simulador_grupos.py` runs a single experimental four-team round robin using
the operational `data/baselines/ranking_mundial_2026.csv` Elo ratings and
`simulador.simular_goles()`. Importing the module loads the ranking but does not
run matches or print output. Run `python simulador_grupos.py` from the project
environment to print the six simulated fixtures and final standings.

The default group remains Spain, Mexico, Japan, and South Africa. All four
identifiers match the canonical `team` values in the operational ranking, so
no identifier correction is required. Each unordered pair is simulated once.

`simular_grupo()` returns `(resultados, tabla, clasificacion)`. `resultados`
contains `(team_a, goals_a, goals_b, team_b)` tuples. `tabla` maps each team to
the existing `PTS`, `GF`, and `GC` fields plus `DG`; `clasificacion` contains
the same team/statistics pairs sorted for display.

Points are derived from the simulated score: a win earns 3, a draw earns 1 for
each team, and a loss earns 0. Goal difference is goals scored minus goals
conceded. Standings retain the existing descending criteria, in order:
`PTS`, `DG`, then `GF`. Python's stable sort leaves teams with identical values
in their original group order; no extra tie-breaker is applied.

These experimental standings do not necessarily implement the complete
official FIFA classification regulations. They apply only the existing
project sorting criteria and are not a complete World Cup tournament
simulation.

Run the simulator tests with:

```sh
python -m unittest discover -s tests -v
```
