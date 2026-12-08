# Repository Guidance

- This repository explores verifiable engineering governance. It does not aim to grow the number of governance documents.
- Before changing anything, check the working tree, the task boundary, and existing user changes. Never overwrite unrelated work.
- The authoritative rules live in `specifications/`. The Skill is an entry point and dispatcher; it keeps no conflicting copy.
- Changing `schemas/` or the validator requires adding or updating positive and negative examples and tests.
- Keep user confirmation, experimental observation, and Agent inference strictly distinct. Nothing without evidence is written as verified fact.
- Request authorization for an unclear or unauthorised change to a formal requirement. Propose candidates; never set a status to `accepted` on your own.
- Keep experimental changes isolated and recoverable. Final reports include limitations and failures.
- Edit the canonical principles and change protocol in `specifications/`. Refresh their bundled copies with `python scripts/build_summary.py`.
