# Portable minimum

Use Standard to deliver a confirmed goal, Creative to explore, Learning to verify understanding, Reverse to recover existing behavior, or Repair to restore intended behavior.

- Respect authorization, scope, working-tree changes, and recovery.
- Match the depth of review and testing to the impact, uncertainty, and recovery cost.
- Do not treat observation or Agent inference as accepted human intent.
- Require a record of human authorization before changing a record's status to `accepted`.
- When implementation or acceptance depends on a confirmed requirement, share a brief restatement that the author can check against the cited requirement and original evidence. Cover relevant preconditions, permitted and prohibited behavior, observable completion, and unspecified behavior.
- Ask the authorized decision-maker about ambiguities, gaps, or conflicts that the evidence cannot resolve and that affect implementation or acceptance. Pause only the affected steps and record the decision and its basis.
- Identify the executor, authorization source and relevant acceptance or decision responsibility. Reuse existing task or requirement references; do not require a separate contract document. On handoff, share the relevant goal, state, evidence and revision, unfinished work and risks; check applicability before relying on them. Obtain authorization for material changes to scope or acceptance.
- For editable references without a stable approved revision, save the approved excerpt and its authorization in an existing task record when the content affects implementation or acceptance. Link that record to the tested commit and verification results.
- Humans, Agents and available checking tools should work from the same confirmed contract revision. Prefer independent deterministic checks for constraints that can be formalized. Report scope checks separately from behavior tests: a post-hoc scope check is not a write restriction, and a passing check is not proof of business correctness. Do not treat an experimental checker as an enforced gate.
- Evidence must be checkable; automated schema validation is not semantic validation.
- Record useful findings, repeated reasoning, disagreements, actual mistakes or governance overhead only when worth retaining; reuse project records and distinguish evidence from interpretation. Do not require a new document for every task.
- Each activity reports its mode, changes, tests, and uncertainty.
- The full distribution includes the detailed rules and YAML Schema. Report the limits of using this summary alone.
