# Validation record

The Windows host ran CPython 3.13.7. Baseline `2101a19` and wave one
`6381796` used the same catalogue. The case study goes from README to
catalogue, orchestrator and owner router, then produces a handoff.

```sh
python -X utf8 scripts/validate-contracts.py --schema schemas/engine-catalog.schema.json --instance catalog/engines.yaml
python -X utf8 scripts/validate-contracts.py --schema schemas/handoff.schema.json --instance docs/kaizen/2026-11-29-practical-algorithm-engineering/sequence-handoff.yaml
python -X utf8 scripts/validate-routing-baseline.py
python -X utf8 scripts/validate-runtime-skill-budget.py --root skills
python -X utf8 scripts/check_token_budget.py . --strict
python -X utf8 scripts/readme_metrics.py --check README.md
python -X utf8 evals/runners/run-contract-evals.py --cases evals/cases --out <scratch-report.json>
```

The catalogue and handoff checks exit 0. The routing baseline ratchet exits
0. The exposed skill metadata budget has zero findings at 255 characters.
The repository instruction byte and class lint also has zero findings.
README metrics meet all six limits. The contract-shape runner reports 77
of 77 passes and exit 0. Those checks establish current paths and envelope
properties. They do not execute the portfolio workflows in a model runner.
See the release workstream for full suite and integration receipts.
