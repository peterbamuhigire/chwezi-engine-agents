# Validator ledger

Windows, 29 November 2026. Each clean snapshot used the tested revision listed below. The raw command transcripts and exit receipts are retained locally. Both suites included their inherited negative controls. A nonzero process exit remains visible even when the same check failed at baseline. Times include concurrent host activity and should not be used to compare implementation speed. Python commands ran in UTF-8 mode. The installed-engine placeholder is the parent of the eleven public catalogue checkouts, and the trial-output placeholder is a temporary evidence directory.

Baseline `6a7dcd801361ecf0847f4c353a00dc9ee1a57832`. Candidate source revisions `42ebf59c8b584c42091f2020e91b5bbce93c8ae1`.

| Check and invocation | Baseline exit / seconds | Candidate exit / seconds | Candidate observation |
|---|---:|---:|---|
| portfolio 0 · `python -X utf8 scripts/check_token_budget.py . --strict` | 0 / 0.9s | 0 / 0.88s | 0 finding(s) |
| portfolio 1 · `python -X utf8 -m pytest -p no:cacheprovider tests -q` | 1 / 982.74s | 1 / 1008.42s | 3 failed, 378 passed, 3 skipped, 24 subtests passed |
| portfolio 10 · `python -X utf8 scripts/validate-kaizen-cards.py` | 0 / 0.63s | 0 / 1.05s |  |
| portfolio 11 · `python -X utf8 scripts/validate-routing-baseline.py` | 0 / 0.83s | 0 / 0.53s |  |
| portfolio 12 · `python -X utf8 scripts/validate-runtime-skill-budget.py --root skills` | 0 / 1.38s | 0 / 0.8s |  |
| portfolio 13 · `python -X utf8 scripts/validate-runtime-skill-budget.py --collisions --ownership evals/routing/ownership.yaml --workspace-root '<installed-engines>'` | 0 / 107.5s | 0 / 83.69s |  |
| portfolio 14 · `python -X utf8 scripts/validate-skill-lifecycle.py --root skills` | 0 / 1.65s | 0 / 0.74s |  |
| portfolio 15 · `python -X utf8 scripts/validate-rule-markers.py '<installed-engines>/chwezi-design-engine/doctrine/references/ai-slop-banned-fonts.md'` | 0 / 9.11s | 0 / 1.44s |  |
| portfolio 16 · `python -X utf8 evals/runners/run-contract-evals.py --cases evals/cases --route-oracles --workspace-root '<installed-engines>' --out '<trial-output>/oracle.json'` | 0 / 107.59s | 0 / 107.61s |  |
| portfolio 17 · `node hooks/test-destructive-bash-gate.js` | 1 / 47.88s | 1 / 64.15s | 61 passed, 60/61 passed |
| portfolio 18 · `node hooks/test-plugin-hook-config.js` | 0 / 1.17s | 0 / 0.4s | 7 passed, 7/7 passed |
| portfolio 19 · `node scripts/generate-plugin-manifest.js --check-marketplace --workspace-root '<installed-engines>'` | 1 / 1.81s | 1 / 0.47s |  |
| portfolio 2 · `python -X utf8 -m unittest discover -s tests -p 'test_*.py'` | 1 / 834.97s | 1 / 954.29s | Ran 319 tests in 938.863s, 1 finding(s) |
| portfolio 20 · `node --test tests/security/install-engine-ownership.test.js` | 0 / 19.33s | 0 / 7.97s |  |
| portfolio 21 · `bash -n scripts/install.sh` | 0 / 0.95s | 0 / 0.68s |  |
| portfolio 22 · `bash -n scripts/update.sh` | 0 / 0.63s | 0 / 0.25s |  |
| portfolio 23 · `bash -n scripts/uninstall.sh` | 0 / 0.65s | 0 / 0.46s |  |
| portfolio 24 · `claude plugin validate .` | 0 / 38.71s | 0 / 17.29s |  |
| portfolio 25 · `python -X utf8 scripts/readme_metrics.py --check README.md` | 0 / 0.79s | 0 / 0.58s |  |
| portfolio 26 · `python -X utf8 scripts/check_readme_preservation.py . 42ebf59c8b584c42091f2020e91b5bbce93c8ae1 HEAD` | 0 / 6.08s | 0 / 4.52s |  |
| portfolio 27 · `python -X utf8 scripts/check_readme_contract.py --engines-root '<installed-engines>'` | 0 / 1.76s | 0 / 1.22s |  |
| portfolio 3 · `python -X utf8 scripts/render_host_files.py --check` | 1 / 597.64s | 1 / 84.53s | 1 finding(s) |
| portfolio 4 · `python -X utf8 scripts/check_public_hygiene.py` | 1 / 528.61s | 1 / 395.31s | 5 finding(s) |
| portfolio 5 · `python -X utf8 scripts/check_public_hygiene.py --repo .` | 1 / 27.07s | 1 / 21.03s | 4 finding(s) |
| portfolio 6 · `python -X utf8 scripts/check_hook_copies.py` | 1 / 249.17s | 1 / 179.97s |  |
| portfolio 7 · `python -X utf8 scripts/refresh_released_commits.py` | 1 / 50.08s | 1 / 48.45s |  |
| portfolio 8 · `python -X utf8 scripts/validate-contracts.py --schema schemas/engine-catalog.schema.json --instance catalog/engines.yaml` | 0 / 12.17s | 0 / 12.86s |  |
| portfolio 9 · `python -X utf8 scripts/validate-no-book-extractions.py --workspace-root '<installed-engines>'` | 0 / 8.08s | 0 / 11.2s |  |
| frozen-overlay-contracts · `python -X utf8 evals/runners/run-contract-evals.py --cases evals/cases --route-oracles --workspace-root '<trial-output>/installed-overlays-final' --out '<trial-output>/overlay-oracles.json'` | 0 / 61.08s | 0 / 47.11s |  |
| isolated-engine-roots · `python -B -X utf8 -m pytest tests/test_engine_roots.py -q` | 0 / 13.59s | 0 / 11.16s | 13 passed Engine root overrides removed. |
| isolated-full-python · `python -B -X utf8 -m pytest -p no:cacheprovider tests -q` | 0 / 1292.65s | 0 / 1133.92s | 381 passed, 3 skipped, 24 subtests passed Engine root overrides removed. |
| npm-build · `npm.cmd run build` | 0 / 27.77s | 0 / 21.4s |  |
| npm-ci · `npm.cmd ci` | 0 / 83.03s | 0 / 76.38s |  |
| npm-test · `npm.cmd test` | 0 / 29.39s | 0 / 23.44s | 6 passed |
| schema-claude-code · `python scripts/validate-contracts.py --schema schemas/adapter-manifest.schema.json --instance ./adapters/claude-code/adapter.yaml` | 0 / 2.21s | 0 / 2.81s |  |
| schema-codex · `python scripts/validate-contracts.py --schema schemas/adapter-manifest.schema.json --instance ./adapters/codex/adapter.yaml` | 0 / 2.68s | 0 / 2.54s |  |
| schema-gemini-cli · `python scripts/validate-contracts.py --schema schemas/adapter-manifest.schema.json --instance ./adapters/gemini-cli/adapter.yaml` | 0 / 2.28s | 0 / 2.72s |  |
| schema-generic · `python scripts/validate-contracts.py --schema schemas/adapter-manifest.schema.json --instance ./adapters/generic/adapter.yaml` | 0 / 2.05s | 0 / 2.69s |  |
| schema-mcp · `python scripts/validate-contracts.py --schema schemas/adapter-manifest.schema.json --instance ./adapters/mcp/adapter.yaml` | 0 / 2.03s | 0 / 2.9s |  |
| schema-opencode · `python scripts/validate-contracts.py --schema schemas/adapter-manifest.schema.json --instance ./adapters/opencode/adapter.yaml` | 0 / 1.84s | 0 / 2.65s |  |
| test_claude_code_adapter · `powershell -NoProfile -File tests/adapters/test_claude_code_adapter.ps1` | 0 / 13.28s | 0 / 5.19s |  |
| test_codex_adapter · `powershell -NoProfile -File tests/adapters/test_codex_adapter.ps1` | 0 / 15.14s | 0 / 5.44s |  |
| test_fork_discovery · `powershell -NoProfile -File tests/install/test_fork_discovery.ps1` | 0 / 4.95s | 0 / 4.29s |  |
| test_install_targets · `powershell -NoProfile -File tests/install/test_install_targets.ps1` | 0 / 17.58s | 0 / 22.18s |  |
| test_mutation_gates · `powershell -NoProfile -File tests/security/test_mutation_gates.ps1` | 0 / 1.99s | 0 / 3.31s |  |
| test_other_host_adapters · `powershell -NoProfile -File tests/adapters/test_other_host_adapters.ps1` | 0 / 16.32s | 0 / 9.98s |  |
| test_path_boundaries · `powershell -NoProfile -File tests/security/test_path_boundaries.ps1` | 0 / 2.3s | 0 / 2.02s |  |
| token-lint · `python '<installed-engines>/chwezi-engine-agents/scripts/check_token_budget.py' --strict .` | 0 / 0.56s | 0 / 0.51s | 0 finding(s) |
| validate_catalog · `powershell -NoProfile -File tests/validate_catalog.ps1` | 0 / 21.3s | 0 / 8.26s |  |

The first full Python runs inherited a workspace-wide engine-root override. That leaks a real sibling into tests designed for empty temporary engine directories. The isolated repeats remove that variable. Cross-engine maintenance checks intentionally use the installed portfolio and also report older unrelated drift.

## Catalogue release validation

Pin refresh and verification used `python scripts/refresh_released_commits.py --write` followed by `--check` with the same eleven-engine snapshot directory supplied to both root options. The retained catalog schema, PowerShell validator, pin and oracle unit tests, and frozen-overlay contract suite were rerun after the two published pins changed.

| Release check | Exit | Seconds |
|---|---:|---:|
| catalog-schema | 0 | 2.59 |
| catalog-powershell | 0 | 5.45 |
| pin-and-oracle-tests | 0 | 207.71 |
| contract-oracles | 0 | 28.8 |
| pin-generator | 0 | 25.55 |

An additional run indexed the SKILL.md files directly from all eleven published revisions selected by this catalogue. The exact released set passed 77/77 contract cases. Across the 39 ranked cases, the first-choice engine matched 33 times and the first-choice skill matched 30 times. This run took 55.65 s.

The whole-package public-hygiene scan reproduced the same four pre-existing machine-path findings in auto-agents on original and retained trees. The README readability check passed all six limits. Both the original and the pre-pin mobile validation failed the public-hygiene and marketplace-count stages. [Mobile validation before pin refresh](https://github.com/peterbamuhigire/chwezi-engine-agents/actions/runs/46233779071). [Pre-cycle hosted validation](https://github.com/peterbamuhigire/chwezi-engine-agents/actions/runs/46177808373).
