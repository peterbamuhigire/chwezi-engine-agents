# Improvement decisions

| Priority | Observed risk | Owner | Smallest change and countercheck | Stop or rollback |
|---|---|---|---|---|
| P1 | Mixed platform and document briefs lost an implementation or document owner. | Orchestrator | Name native, shared and document owners by the requested decision. Verify mixed/negative requests, existing catalogue cases and a missing platform runtime. | Revert the handoff paragraph if unrelated routing regresses. Preserve the design gate and restrict any release-pin refresh to published owners. |

The owner rechecks on 13 December 2026 or earlier if the service, mobile SDK or catalogue changes. The judged result is in the [experiment record](03-experiment-log.md).
