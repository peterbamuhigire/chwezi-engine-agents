# Mobile ownership routing study

The portfolio lexical ranker read the installed public catalogue, substituting only the two subject domain checkouts for each comparison. It used the same queries and the same unrelated owners at both revisions. This measures discovery through indexed skill metadata. The orchestrator handoff also requires the human or model to name multiple owners where the job warrants it.

| Ordinary request | Original first result | Candidate first result |
|---|---|---|
| Set initial VoiceOver focus on the iPhone SwiftUI reservation receipt when recovering connectivity. | `chwezi-design-engine/ios-ui-ux-design` | `chwezi-dev-engine/ios-development` |
| Preserve a pending reservation when Android recreates the process during a delayed search. | `chwezi-dev-engine/android-development` | `chwezi-dev-engine/android-development` |
| Choose whether to share Kotlin eligibility decisions between an iPhone and Android app. | `chwezi-dev-engine/android-development` | `chwezi-dev-engine/kmp-development` |
| Produce a documented test plan and architecture decision record with requirement traceability and release evidence for a native phone reservation. | `chwezi-sdlc-documentation/09-traceability-engineering` | `chwezi-sdlc-documentation/09-traceability-engineering` |
| Repair iPhone VoiceOver focus and the Android Activity recreation bug; both native hosts have separate issues. | `chwezi-design-engine/ios-ui-ux-design` | `chwezi-design-engine/ios-ui-ux-design` |
| Write a requirements traceability matrix for a payroll migration. | `chwezi-sdlc-documentation/09-traceability-engineering` | `chwezi-sdlc-documentation/09-traceability-engineering` |

Indexed 1103 and 1103 skill documents. Other catalogue entries were held fixed. The three single implementation decisions improved from one correct first skill to three. The mixed document request still ranks traceability first. The orchestrator must specify the test plan and ADR as distinct deliverables. The dual native fault still ranks Design first, which supplies the design gate but cannot own both fixes. The payroll control stayed with traceability at both revisions.

To reproduce, load `catalog/engines.yaml` with `scripts/lexical_routing.py`, run `discover_engine` on each available entry, construct one `LexicalIndex` and call `rank` for each sentence above. The index does not consume the orchestrator’s prose. The reranked implementations result from the Engineering owner’s skill descriptions. The independently replayed ownership decisions assess the orchestrator separately.
