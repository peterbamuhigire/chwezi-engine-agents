# Executed validator ledger

Windows, Python 3.13.7, 29 November 2026. Baseline 2101a19728881c4c07577a183af0b808dfbf16ed. The table gives observed process exit and elapsed wall seconds. A deliberate rejection has its expected exit in the command row. Tests ran alongside other validation and local reading. Elapsed times describe this host and include contention. A dash means no separate invocation at that stage. This ledger includes failed runs and separate repeat checks.

AGENTS plus README startup inventory, o200k_base: 18,699 baseline and 18,678 retained against 8,000 tokens. The SDLC layout requires a direct count of those files. A skill-size lint and a startup scenario measure different things. Runtime and billing context is recorded [separately](runtime-and-sources.md).

Baseline revisions: 2101a19728881c4c07577a183af0b808dfbf16ed.

Final revisions: 2f0f6fd34a5bd5145bb218ca95434a0a4a69ce0c.

Retained revisions: 55478260dbf0dd857b677beb5be52f97903ad48c.

Verified revisions: 55478260dbf0dd857b677beb5be52f97903ad48c.

Repeat revisions: 55478260dbf0dd857b677beb5be52f97903ad48c, de4a3a538aafa47434c2f58b9d70679818b334e5.

| Check and command | Baseline | First candidate | Retained suite | Cost handoff rerun | Targeted recheck | Isolated repeat | Observation |
|---|---:|---:|---:|---:|---:|---:|---|
| portfolio 0 · `python -X utf8 scripts/check_token_budget.py . --strict` | 0 / 0.59s | 0 / 1.66s | 0 / 1.25s | — | — | — | 0 finding(s) |
| portfolio 1 · `python -X utf8 -m pytest -p no:cacheprovider tests -q` | 0 / 731.97s | 0 / 1631.42s | 0 / 2364.28s | — | — | — | 385 passed, 1 skipped, 24 subtests passed |
| portfolio 10 · `python -X utf8 scripts/validate-kaizen-cards.py` | 0 / 0.61s | 0 / 0.84s | 0 / 0.6s | — | — | — |  |
| portfolio 11 · `python -X utf8 scripts/validate-routing-baseline.py` | 0 / 0.94s | 0 / 1.22s | 0 / 0.79s | — | — | — |  |
| portfolio 12 · `python -X utf8 scripts/validate-runtime-skill-budget.py --root skills` | 0 / 1.41s | 0 / 2.21s | 0 / 1s | — | — | — |  |
| portfolio 13 · `python -X utf8 scripts/validate-runtime-skill-budget.py --collisions --ownership evals/routing/ownership.yaml --workspace-root '<installed-engines>'` | 0 / 78.24s | 0 / 229.49s | 0 / 28.74s | — | — | — |  |
| portfolio 14 · `python -X utf8 scripts/validate-skill-lifecycle.py --root skills` | 0 / 1.46s | 0 / 76.4s | 0 / 0.94s | — | — | — |  |
| portfolio 15 · `python -X utf8 scripts/validate-rule-markers.py '<installed-engines>/chwezi-design-engine/doctrine/references/ai-slop-banned-fonts.md'` | 0 / 1.34s | 0 / 27.51s | 0 / 0.52s | — | — | — |  |
| portfolio 16 · `python -X utf8 evals/runners/run-contract-evals.py --cases evals/cases --route-oracles --workspace-root '<installed-engines>' --out '<trial-output>/oracle.json'` | 0 / 85.28s | 0 / 428.64s | 0 / 29.73s | — | — | — |  |
| portfolio 17 · `node hooks/test-destructive-bash-gate.js` | 1 / 93.53s | 1 / 690.21s | 0 / 36.5s | — | — | — | 61 passed, 61/61 passed |
| portfolio 18 · `node hooks/test-plugin-hook-config.js` | 0 / 1.01s | 0 / 2.52s | 0 / 0.44s | — | — | — | 7 passed, 7/7 passed |
| portfolio 19 · `node scripts/generate-plugin-manifest.js --check-marketplace --workspace-root '<installed-engines>'` | 1 / 1.45s | 1 / 87.67s | 1 / 0.45s | — | — | — |  |
| portfolio 2 · `python -X utf8 -m unittest discover -s tests -p 'test_*.py'` | 1 / 602.18s | 1 / 1230.26s | 0 / 1211.37s | — | — | — | Ran 319 tests in 1185.174s, 1 finding(s) |
| portfolio 20 · `node --test tests/security/install-engine-ownership.test.js` | 0 / 18.02s | 0 / 471.95s | 0 / 9.11s | — | — | — |  |
| portfolio 21 · `bash -n scripts/install.sh` | 0 / 0.69s | 0 / 55.45s | 0 / 0.29s | — | — | — |  |
| portfolio 22 · `bash -n scripts/update.sh` | 0 / 0.67s | 0 / 59.41s | 0 / 0.3s | — | — | — |  |
| portfolio 23 · `bash -n scripts/uninstall.sh` | 0 / 0.9s | 0 / 15.57s | 0 / 0.36s | — | — | — |  |
| portfolio 24 · `claude plugin validate .` | 0 / 31.45s | 0 / 574.76s | 0 / 11.03s | — | — | — |  |
| portfolio 25 · `python -X utf8 scripts/readme_metrics.py --check README.md` | 0 / 1.4s | 0 / 9.51s | 0 / 0.71s | — | — | — |  |
| portfolio 26 · `python -X utf8 scripts/check_readme_preservation.py . 55478260dbf0dd857b677beb5be52f97903ad48c HEAD` | 0 / 9.12s | 0 / 38.67s | 0 / 3.28s | — | — | — |  |
| portfolio 27 · `python -X utf8 scripts/check_readme_contract.py --engines-root '<installed-engines>'` | 0 / 1.88s | 0 / 11.99s | 0 / 1.04s | — | — | — |  |
| portfolio 3 · `python -X utf8 scripts/render_host_files.py --check` | 1 / 234.24s | 1 / 163.08s | 1 / 673.58s | — | — | — | 1 finding(s) |
| portfolio 4 · `python -X utf8 scripts/check_public_hygiene.py` | 1 / 391.97s | 1 / 249.47s | 1 / 2462.7s | — | — | — | 5 finding(s) |
| portfolio 5 · `python -X utf8 scripts/check_public_hygiene.py --repo .` | 1 / 18.05s | 1 / 13.05s | 1 / 12.5s | — | — | — | 4 finding(s) |
| portfolio 6 · `python -X utf8 scripts/check_hook_copies.py` | 1 / 231.18s | 1 / 70.73s | 1 / 143.87s | — | — | — |  |
| portfolio 7 · `python -X utf8 scripts/refresh_released_commits.py` | 1 / 41.07s | 1 / 66.22s | 1 / 19.76s | — | — | — |  |
| portfolio 8 · `python -X utf8 scripts/validate-contracts.py --schema schemas/engine-catalog.schema.json --instance catalog/engines.yaml` | 0 / 2.54s | 0 / 10.51s | 0 / 1.39s | — | — | — |  |
| portfolio 9 · `python -X utf8 scripts/validate-no-book-extractions.py --workspace-root '<installed-engines>'` | 0 / 11.83s | 0 / 15.37s | 0 / 6.15s | — | — | — |  |
| frozen-overlay-contracts · `python -X utf8 evals/runners/run-contract-evals.py --cases evals/cases --route-oracles --workspace-root '<trial-output>/installed-overlays-final' --out '<trial-output>/overlay-oracles.json'` | 0 / 89.97s | 0 / 96.3s | — | — | — | — |  |
| handoff-membership · `python scripts/validate-contracts.py --schema schemas/handoff.schema.json --instance docs/kaizen/2026-11-29-data-science-text-analytics-production-ml/queue-handoff.json --catalog catalog/engines.yaml` | — | 0 / 6.01s | — | — | — | — |  |
| isolated-shell-controls · `node hooks/test-destructive-bash-gate.js` | — | — | — | — | — | 0 / 28.17s | 61 passed, 61/61 passed |
| isolated-unittest · `python -X utf8 -m unittest discover -s tests -p 'test_*.py'` | 0 / 1388.2s | 0 / 1494s | — | — | — | — | Ran 319 tests in 1477.551s, 1 finding(s) |
| npm-build · `npm.cmd run build` | 0 / 49.14s | 0 / 38.31s | 0 / 14.81s | — | — | — |  |
| npm-ci · `npm.cmd ci` | 0 / 174.93s | 0 / 121.29s | 0 / 81.84s | — | — | — |  |
| npm-test · `npm.cmd test` | 0 / 38.69s | 0 / 33.64s | 0 / 14.05s | — | — | — | 6 passed |
| owner-status · `python -m pytest tests/test_handoff_catalogue.py -q` | — | — | — | — | 0 / 18.08s | — | 2 passed |
| post-study-ownership · `python scripts/validate-contracts.py --schema schemas/handoff.schema.json --instance docs/kaizen/2026-11-29-data-science-text-analytics-production-ml/queue-handoff.json --catalog catalog/engines.yaml` | — | — | — | — | — | 0 / 0.88s |  |
| post-study-unit · `python -m pytest tests/test_handoff_catalogue.py -q` | — | — | — | — | — | 0 / 2.65s | 2 passed |
| schema-claude-code · `python scripts/validate-contracts.py --schema schemas/adapter-manifest.schema.json --instance ./adapters/claude-code/adapter.yaml` | 0 / 6.35s | 0 / 7.25s | 0 / 1.91s | — | — | — |  |
| schema-codex · `python scripts/validate-contracts.py --schema schemas/adapter-manifest.schema.json --instance ./adapters/codex/adapter.yaml` | 0 / 6.23s | 0 / 4.59s | 0 / 1.92s | — | — | — |  |
| schema-gemini-cli · `python scripts/validate-contracts.py --schema schemas/adapter-manifest.schema.json --instance ./adapters/gemini-cli/adapter.yaml` | 0 / 27.12s | 0 / 3.34s | 0 / 1.84s | — | — | — |  |
| schema-generic · `python scripts/validate-contracts.py --schema schemas/adapter-manifest.schema.json --instance ./adapters/generic/adapter.yaml` | 0 / 4.47s | 0 / 6.72s | 0 / 1.63s | — | — | — |  |
| schema-mcp · `python scripts/validate-contracts.py --schema schemas/adapter-manifest.schema.json --instance ./adapters/mcp/adapter.yaml` | 0 / 5.5s | 0 / 9.88s | 0 / 2.05s | — | — | — |  |
| schema-opencode · `python scripts/validate-contracts.py --schema schemas/adapter-manifest.schema.json --instance ./adapters/opencode/adapter.yaml` | 0 / 5.4s | 0 / 7.89s | 0 / 1.98s | — | — | — |  |
| test_claude_code_adapter · `powershell -NoProfile -File tests/adapters/test_claude_code_adapter.ps1` | 0 / 8.77s | 0 / 23.54s | 0 / 3.76s | — | — | — |  |
| test_codex_adapter · `powershell -NoProfile -File tests/adapters/test_codex_adapter.ps1` | 0 / 19.06s | 0 / 44.01s | 0 / 3.26s | — | — | — |  |
| test_fork_discovery · `powershell -NoProfile -File tests/install/test_fork_discovery.ps1` | 0 / 9.46s | 0 / 27.77s | 0 / 4.1s | — | — | — |  |
| test_install_targets · `powershell -NoProfile -File tests/install/test_install_targets.ps1` | 0 / 45.18s | 0 / 68.62s | 0 / 12.28s | — | — | — |  |
| test_mutation_gates · `powershell -NoProfile -File tests/security/test_mutation_gates.ps1` | 0 / 6.17s | 0 / 4.53s | 0 / 1.68s | — | — | — |  |
| test_other_host_adapters · `powershell -NoProfile -File tests/adapters/test_other_host_adapters.ps1` | 0 / 19.74s | 0 / 98.55s | 0 / 7.41s | — | — | — |  |
| test_path_boundaries · `powershell -NoProfile -File tests/security/test_path_boundaries.ps1` | 0 / 6.82s | 0 / 8.48s | 0 / 1.78s | — | — | — |  |
| token-lint · `python '<installed-engines>/chwezi-engine-agents/scripts/check_token_budget.py' --strict .` | 0 / 9.2s | 0 / 1.2s | 0 / 0.37s | — | — | — | 0 finding(s) |
| validate_catalog · `powershell -NoProfile -File tests/validate_catalog.ps1` | 0 / 8.34s | 0 / 30.81s | 0 / 3.87s | — | — | — |  |

## Nonzero results and practical scope

- baseline, 17-test-destructive-bash-gate, exit 1. FAIL — --no-force-with-lease is not mistaken for a force option (expected exit 0, got 2), FAIL — ordinary source-to-destination refspec is allowed (expected exit 0, got 2)
- baseline, 19---check-marketplace, exit 1. See the normal command and exit above. Related isolated or targeted controls are listed separately.
- baseline, 2-utf8, exit 1. FAIL: test_a_file_is_not_an_engine (test_engine_roots.EngineRootsTests.test_a_file_is_not_an_engine), FAIL: test_duplicate_roots_are_collapsed (test_engine_roots.EngineRootsTests.test_duplicate_roots_are_collapsed)
- baseline, 3-utf8, exit 1. business-plan-skills: 1 finding(s), chwezi-accounting-doctrine: 1 finding(s)
- baseline, 4-utf8, exit 1. chwezi-sdlc-documentation: 5 finding(s), chwezi-dev-engine: 5 finding(s)
- baseline, 5-utf8, exit 1. chwezi-engine-agents: 4 finding(s)
- baseline, 6-utf8, exit 1. See the normal command and exit above. Related isolated or targeted controls are listed separately.
- baseline, 7-utf8, exit 1. See the normal command and exit above. Related isolated or targeted controls are listed separately.
- final, 17-test-destructive-bash-gate, exit 1. FAIL — --no-force-with-lease is not mistaken for a force option (expected exit 0, got 2), FAIL — ordinary source-to-destination refspec is allowed (expected exit 0, got 2)
- final, 19---check-marketplace, exit 1. See the normal command and exit above. Related isolated or targeted controls are listed separately.
- final, 2-utf8, exit 1. FAIL: test_a_file_is_not_an_engine (test_engine_roots.EngineRootsTests.test_a_file_is_not_an_engine), FAIL: test_duplicate_roots_are_collapsed (test_engine_roots.EngineRootsTests.test_duplicate_roots_are_collapsed)
- final, 3-utf8, exit 1. business-plan-skills: 1 finding(s), chwezi-accounting-doctrine: 1 finding(s)
- final, 4-utf8, exit 1. chwezi-sdlc-documentation: 5 finding(s), chwezi-dev-engine: 5 finding(s)
- final, 5-utf8, exit 1. chwezi-engine-agents: 4 finding(s)
- final, 6-utf8, exit 1. See the normal command and exit above. Related isolated or targeted controls are listed separately.
- final, 7-utf8, exit 1. See the normal command and exit above. Related isolated or targeted controls are listed separately.
- retained, 19---check-marketplace, exit 1. See the normal command and exit above. Related isolated or targeted controls are listed separately.
- retained, 3-utf8, exit 1. business-plan-skills: 1 finding(s), chwezi-accounting-doctrine: 1 finding(s)
- retained, 4-utf8, exit 1. chwezi-sdlc-documentation: 5 finding(s), chwezi-dev-engine: 5 finding(s)
- retained, 5-utf8, exit 1. chwezi-engine-agents: 4 finding(s)
- retained, 6-utf8, exit 1. See the normal command and exit above. Related isolated or targeted controls are listed separately.
- retained, 7-utf8, exit 1. See the normal command and exit above. Related isolated or targeted controls are listed separately.

An inherited workspace-wide comparison finds unrelated owner catalogue drift. Only the two owners published by this cycle are eligible for a pin refresh. The eleven-owner envelope and independent strict owner checks have separate receipts. Environment-isolated repeats are listed separately.

## Concurrent main integration

The separate algorithm cycle reached main at `ce676efdf64b58bd05a9ad8807270315a24fc198`. This cycle integrated it at `74afa62dd87277c5acbf468c4d7b141fb8d58b5c`. Both README entries and both owners’ task records survived. The algorithm and repair queue handoffs each passed the normal validator on the integrated checkout. The combined AGENTS.md and README.md measured 18,799 tokens with o200k_base, above the 8,000-token startup target.

## Released owners and integrated catalogue

The owner generator updated the two cycle-owned public pins. Engineering `81a7b60b1deb4552420243f7e199eccb77cf5680` and SDLC `e41b926f6f8970340baebd73d9acd07d49e5d530` were each verified on their remote main and reconciled locally. The generator checked all 11 catalogue pins against their respective release commits. The installed-owner overlay passed 77/77 contract cases. Lexical first choice reached the intended engine in 33/39 cases and the intended skill in 30/39. Three of four required companion skills appeared in the first five results. Live host dispatch remains unassessed.

Pin and route runner unit suite: 47 passed. All five checks ran at `17977793290aa9f972726a15581751369a426e16`.

| Check | Exit | Seconds |
|---|---:|---:|
| catalog-schema | 0 | 1.07 |
| catalog-powershell | 0 | 2.2 |
| pin-and-oracle-tests | 0 | 82.84 |
| contract-oracles | 0 | 14.9 |
| pin-generator | 0 | 8.21 |

The suite marketplace previously advertised 168 skills for Engineering. Its published manifest contains 169. The normal checker moved from 22 correct and one mismatch (exit 1) to 23 correct and zero mismatches (exit 0) after the count was updated. Run `node scripts/generate-plugin-manifest.js --check-marketplace --workspace-root <installed-engines> --suite-root .` from this repository.
