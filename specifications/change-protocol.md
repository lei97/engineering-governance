# Change Protocol

<!-- change-protocol-version: 2 -->

Use the existing issue, pull request, or verification record when a decision needs durable evidence.

## Changes to commitments

- **Requirement or acceptance change.** Cite the current requirement and proposed change. Identify affected criteria, contracts, implementation, and tests. Obtain a ruling for changes outside existing authorization. Update the authoritative record and cite the decision that covers the revised criteria.
- **Scope expansion.** Identify the added work, its effect on acceptance, and its verification cost. Proceed within existing authorization. Seek a decision if the additional work exceeds it.

If acceptance depends on editable material with no stable revision, save the approved excerpt and authorization in the existing task record. Link the record to the tested revision and results.

## Handoff

Use the same authorized requirement revision across people, agents, and tools. In an existing project record, give the next owner the goal, current state, applicable evidence, and open decisions. Identify who can verify or accept the result when that affects the handoff.

## Findings and retries

Check findings against the baseline and the current acceptance criteria. Resolve defects that block acceptance or introduce an unacceptable regression. Track unrelated existing defects and technical debt separately when follow-up is warranted. Keep unconfirmed findings as hypotheses. Escalate serious safety or data-loss risks through the project's release rules regardless of their age.

When attempts repeatedly fail under the same premise, stop repeating the fix. Test the premise with a check that could disprove it. Continue when new evidence or a changed approach warrants the cost.

## Verification and acceptance

Reuse deterministic checks for constraints they cover. Report scope checks and behavior tests separately. Keep experimental checks advisory until the project authorizes them as gates.

Choose checks by the uncertainty they resolve, their cost, and their dependencies. When feasible, run cheaper checks first and resolve blocking findings before authorizing a costly acceptance run. Identify the candidate revision, resource prerequisites, expected evidence, and acceptance scope. Early device investigation is appropriate when it answers a question that cheaper evidence cannot resolve.

Recheck the applicability of earlier evidence when the candidate, criteria, or relevant environment changes. Reuse evidence with a traceable basis and rerun affected checks. Give a recovery condition for required checks blocked by resources or budget. Mark outcomes with insufficient evidence as unresolved. Close the task when the current criteria have applicable evidence and blocking findings are resolved.
