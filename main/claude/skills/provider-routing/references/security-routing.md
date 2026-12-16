# Security routing

Security keeps its capability split. Review is read-only. Implementation starts only from an approved security contract, and it has one writer.

## Which entry point

The `security-audit` skill is a user install, not harness source. Use the rows that name it only on a machine that has it.

| Request | Route |
|---|---|
| A security question, or the security review of one change the user asked for | `security-audit` in the main session: guidance mode, or its diff review |
| A fresh-context read of a security-sensitive Plan before approval | `security-reviewer`. The brief may name `security-audit` method files, for example `THREAT-MODEL.md` or `ATTACK-CLASSES.md` |
| Implementation of an approved security contract | `security-executor` |
| A full audit or a pen test that the user asked for | The full-audit workflow of `security-audit` |

`security-audit` supplies the method: what to look for and what a finding must show. The harness roles supply the capability boundary. When a row names both, the boundary of the role applies.

## When `security-audit` starts agents

- Outside a full audit, the harness cost test decides. A guidance-mode suggestion to launch focused agents is not a reason to delegate.
- In a full audit, the skill states the agent count, the model and the time, then waits for approval. That approval is the user's opt-in to the fan-out. The `Workflow` tool still needs its own opt-in.
- Its reviewers run as `general-purpose` with an explicit model, as its `DELEGATION.md` requires. `general-purpose` has no pin, so the explicit model does not break the omit-model rule for named roles.
- Every launch keeps the fixed `[LEAF_DISPATCH]` and `[LEAF_RESULT]` records and one ledger row with class `review`. Those agents never delegate further.
- Its checkers and verifiers are review evidence. They are not the outcome `verifier`, and they do not use its quota.
