# Baseline, two review waves and final transfer

Original 2101a19728881c4c07577a183af0b808dfbf16ed. First candidate 285bb177575c9cb2ba5ed200d15fbfd7ebecc393. Second candidate 2f0f6fd34a5bd5145bb218ca95434a0a4a69ce0c. The reviewer froze the first candidate before revealing the independent challenge and preserved original failed cases when a later repair was made.

| Check | Baseline | Wave one | Wave two and sealed |
|---|---|---|---|
| Selected owners | Shape validator accepts an unregistered ID and a release instruction | Ownership narrative improves, but shape-only CLI still accepts that envelope | Optional catalogue check accepts the two registered owners and rejects duplicate/unknown IDs. After the initial holdout, a fresh checker trial returns 0 for available, 2 for pending, unassessed or absent declaration. |
| Mixed intent and ambiguous briefs | General handoff with no analytical decision sequence | Names reporting, replay, prediction, manual lookup | Distinct owner/skill table, ordered handoff with blockers, clarify operator action before fitting a model. |
| Lexical proxy | Installed-overlay contracts 77/77 | Textual ownership does not automatically change search rank | 77/77. In the reviewer’s four separately worded requests, exact skill at rank one 0/4, owning engine 1/4 for baseline and revised. In another eight-brief catalogue trial the descriptive request moved from rate limiting to data analytics after the engineering owner updated its entry. |

The other seven top hits in the eight-brief trial stayed stable. Missing-source and generic requests illustrate why a ranked title cannot establish evidence, a chosen method or readiness. Verify the catalogue declaration and local router before handoff. The owner’s [worked handoff](queue-handoff.json) carries a staffed fallback and unresolved user trial.

Run from the repository root.

~~~sh
python scripts/validate-contracts.py --schema schemas/handoff.schema.json --instance docs/kaizen/2026-11-29-data-science-text-analytics-production-ml/queue-handoff.json --catalog catalog/engines.yaml
python -m pytest tests/test_handoff_catalogue.py -q
~~~

See [runtime and source checks](runtime-and-sources.md) for the fitted model, the deterministic procedures and unmeasured outcomes.

## Independent transfer after both readings

Revision `de4a3a538aafa47434c2f58b9d70679818b334e5`. The ordinary worked handoff and a blocked handoff passed schema and catalogue validation. A made-up owner passed original shape-only validation and exited 2 with the catalogue check. An available registered engine assigned outside its role passed structural checks at both revisions. Applying the documented ownership rules separately kept approval with the accountable owner and held the handoff.

The local independent review preserved the original failures, tested commands and input identities. Its SHA-256 is `551a6fe39eb52cd6fe8db35be8902f0245d924169e608cdc1f731d3220ceef8a`. The [validation record](04-validation-record.md) includes the clean-checkout rerun.
