# Governance Principles

- **Grounds.** Base consequential decisions on evidence that applies. Distinguish authorized requirements, observations, and inferences. Refer any conflict between implementation and confirmed intent to the requirement owner.
- **Boundaries.** Check the working tree before edits. Protect unrelated work and stay within the authorized scope, resources, and contracts. Keep experiments isolated and reversible.
- **Commitments.** Before a costly, high-impact, or hard-to-reverse action, share the intended action, grounds, expected outcome, and what would invalidate the decision. Proceed with routine, reversible work under existing authorization.
- **Evidence.** Use checkable evidence to judge each current acceptance criterion. Record human authorization before assigning `accepted` and track implementation and verification separately. Report results, checks, and any unresolved limits or decisions.
- **Economy.** Scale governance to impact, uncertainty, and recovery cost. Start with existing issues, diffs, tests, CI, and logs. Reconstruct what is cheap and reliable, and retain authorized decisions or evidence that is costly to recover. Review governance steps for their demonstrated value.

## Requirement interpretation

When interpretation affects implementation or acceptance, cite the confirmed requirement and its original evidence. Share a short restatement the author can check, covering relevant preconditions, allowed and prohibited behavior, and observable completion. Keep unspecified behavior open.

Seek an authorized ruling when an unresolved ambiguity, gap, or conflict changes implementation or acceptance. Pause the dependent work and record the ruling with its source. Continue independent authorized work.

## Modes

Choose Standard for a confirmed goal, Creative for exploration, Learning for testable understanding, Reverse for recovering existing behavior, or Repair for a deviation from expected behavior. Default to Standard when unsure. Modes can be combined or switched with a stated reason. The same authorization and evidence rules apply throughout.
