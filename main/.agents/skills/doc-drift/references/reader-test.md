# Reader test

A fresh reader who has only the document finds gaps that its author and
`writing-lint` miss. Examples are sections that contradict each other, counts
that do not match the content, and instructions that nobody can act on.

Run it when other people or agents will work from a document that they did
not write. One run cost about 65,000 tokens for one document in the
2026-12-15 trial, so skip it where a wrong reading costs less than that.

## Route

Dispatch one `general-purpose` agent for each document, and pass
`model: opus`. The explicit model keeps the same reader when the main session
runs another model. The agent reads and never edits. Its report is review
evidence, not a verifier verdict.

## Brief

- **Target**: one absolute path. Tell the agent to read only that file and not
  to follow its links.
- **Audience**: say who reads the document and which vocabulary they already
  know. Tell the agent not to report a term only because the document does not
  define it.
- **Write-back**: before it judges anything, the agent writes back what it
  understood. It gives the document's purpose, and then the system that the
  document describes, taken from this file alone. Any section that it cannot
  write back is a Blocker.
- **Search**: then the agent looks for three things. The first is a place
  where the document disagrees with itself. The second is a count or a
  reference that does not match the content. The third is an instruction that
  a reader cannot carry out.
- **Return**: the write-back first. Then one entry for each finding, with a
  severity (Blocker, Major, or Nit) and the line numbers or a short quote.
  Each entry states the problem in one or two sentences.

## Read the result

Check each finding against the document before you edit. In the 2026-12-15
trial, a reader without an audience line found 37 issues in two documents. 23
held, four of them after a policy decision, and 14 were vocabulary that the
audience already knew. With an audience line, the same model found 7 of 8
known issues in one document and reported 1 vocabulary item. A write-back
that differs from what you meant is a finding, even when no single line is
wrong.

This file adapts the comprehension reviewer of an upstream project; see
`../ATTRIBUTION.md` for the source, the licence notice, and what changed.
