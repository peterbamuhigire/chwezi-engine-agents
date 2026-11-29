# Route an algorithm request

“Our gate counters resend readings after reconnecting. Make the exact minute
count faster. I'm unsure which readings are duplicates.”

Start with the [portfolio README](../../../README.md) and locate the owners in
the [catalogue](../../../catalog/engines.yaml). The
[orchestrator](../../../core/instructions/engine-orchestrator.md) sends the
unclear event identity and ordering rules to the input-contract owner first.
If engineering assumes that arrivals are ordered or drops records based on
the displayed count, a faster implementation may change the result seen by
the operator. The engineering owner can compare candidates once the approved
contract defines the result. The test-plan owner consumes those findings to
specify acceptance.

Use the [versioned handoff](sequence-handoff.yaml) for the open decision,
the engine identifiers and the sequence. This standalone example uses
synthetic events and leaves the unresolved contract, implementation evidence
and release decision open. Check the shape from the repository root.

```sh
python -X utf8 scripts/validate-contracts.py --schema schemas/handoff.schema.json --instance docs/kaizen/2026-11-29-practical-algorithm-engineering/sequence-handoff.yaml
```

The schema check verifies the envelope. It cannot establish that the handoff's
statements are accurate or that a recipient can execute the next operation.
