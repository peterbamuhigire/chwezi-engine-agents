# Evidence coverage across ten dimensions

Initial published score **50/100**, with a ceiling of 65. Retained local evidence coverage **80/100**. Two observations per dimension are worth 50 points each. A point requires a demonstrated result. Missing coverage earns zero. These scores summarize the explicitly listed checks, not product or organization-wide maturity.

| Dimension | Two observable checks | Initial /100 | Retained /100 | Evidence and limits |
|---|---|---:|---:|---|
| Product decision | Route a broad brief; distinguish descriptive, replay, prediction and lookup intents. | 50 | 100 | Existing engine range plus tested ownership table and cross-engine lexical trial. |
| Architecture and ownership | Keep owners in the catalogue; specify an ordered mixed engineering→SDLC handoff. | 50 | 100 | Catalogue and the materialized handoff. |
| Correctness and dependency hygiene | Validate handoff shape; validate selected owner IDs/status against the supplied catalogue. | 50 | 100 | Shape-only baseline and strict positive, pending and unknown cases. |
| Test depth | Exercise handoff contracts; exercise duplicate and undeclared owners. | 50 | 100 | Existing contracts plus targeted new cases. |
| Security and privacy | Document permission boundaries; verify a live release authorization. | 50 | 50 | No live release was authorized or simulated by contract validation. |
| Reliability and capacity | Describe unavailable capability; observe hosted discovery under outage. | 50 | 50 | Catalogue receipt and offline workflow. No live host outage. |
| Data integrity and audit | Maintain a versioned catalogue; test status changes without silently selecting a new owner. | 50 | 100 | Available, pending, absent and unassessed integration controls. |
| Operator experience | Explain ambiguous ownership; observe representative users resolving an ambiguous request. | 50 | 50 | Orchestrator asks for output, deadline and approved evidence. User study open. |
| Build and recovery | Exercise the local contract suite; demonstrate deployment rollback for the coordinated service. | 50 | 50 | 77 local portfolio cases. Deployment belongs to the delivery owner. |
| Documentation and handoff | Name the routing owner; offer a concrete handoff containing evidence and open blockers. | 50 | 100 | README, public handoff and strict catalogue CLI. |

For each row, two demonstrated checks are PASS in the listed scope with direct evidence. One of two is partial coverage, and an unexecuted criterion is NOT_ASSESSED. A directly observed wrong decision is FAIL even where a second criterion passes. Confidence is limited to these fixtures and versions. The revision, primary case panels, stop conditions and cap were frozen before implementation. This numerical crosswalk was computed afterwards from the pinned evidence, so it is a retrospective audit and was not a preregistered forecast. See the [experiments](03-experiment-log.md) and [command ledger](04-validation-record.md).
