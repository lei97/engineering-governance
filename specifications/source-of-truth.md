# Source of Truth

1. Identify the authority for each claim and its scope. A signed requirement, decision, observed device behavior, code, or experiment can establish different facts. Treat task context as a selection of inputs.
2. Use each YAML record to index one item of knowledge or express one set of constraints. Link to original material when readers need its details.
3. `origin` points to a `source` record. Its `location` stores a path or identifier. Check source accessibility and sufficiency separately.
4. `relations` carries typed references. Validation checks target existence, type, and self-reference. Assess change impact using the affected contracts, implementation, and tests.
5. Use `proposed` for candidates, including draft requirements derived from observations. Record the human decision when moving a requirement to `accepted`. The validator checks record structure and reference integrity. Confirm authorization and meaning from the underlying evidence.
