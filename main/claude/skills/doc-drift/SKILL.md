---
name: doc-drift
description: |
  Compare one design document or README with the current code and report where they disagree, with a citation on both sides. Report only; never edit. Use when the user asks whether a document is stale or matches the code, and before a branch is merged.
  觸發：「文件跟程式碼對得上嗎」「查 drift」「這份文件過期了嗎」「合併前查過期主張」。
  不觸發：寫新文件、程式碼審查、一次查完整個資料夾。
disable-model-invocation: true
---

# Doc Drift for Claude

Read and follow the [shared instructions](shared-instructions.md) completely
before acting. This wrapper only makes Claude's invocation policy explicit: the
user runs it with `/doc-drift`. The shared file remains the authoritative
workflow.
