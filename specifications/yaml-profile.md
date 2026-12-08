# YAML Profile

Use one UTF-8 YAML document per `.yaml` file. Each document has one top-level mapping with unique scalar keys. Follow the [record schema](../schemas/knowledge.schema.json) for required fields, ID format, and references.

Keep meaning in field values. Use block scalars for multiline prose and describe observable behavior. Every leaf scalar is read as a string, including values that other loaders interpret as dates, booleans, or numbers. Quote such text for clarity, for example `location: "20261202"`. Before adopting another parser, compare its structure and scalar values with the validator on the same records.

Keep the syntax to mappings, sequences, and scalars. Anchors, aliases, explicit tags, merge keys, and complex keys are outside this profile.

Run the validator over the full record directory so it can check ID uniqueness and resolve references across files. Use the [source of truth rules](source-of-truth.md) to review meaning and authorization.
