---
name: doc-drift
description: |
  Compare one design document or README with the current code and report where they disagree, with a citation on both sides. Report only; never edit. Use when the user asks whether a document is stale or matches the code, and before a branch is merged.
  觸發：「文件跟程式碼對得上嗎」「查 drift」「這份文件過期了嗎」「合併前查過期主張」。
  不觸發：寫新文件、程式碼審查、一次查完整個資料夾。
---

# Doc Drift

Check one document per run, so the report stays short enough to review. One
run still costs a lot: about 170,000 tokens for a 470-line document in a
2026-12-15 trial. Run it where a stale claim would cost more than that.

## Procedure

1. Read the document. List each concrete claim it makes about the code: a
   file, symbol, field, count, command, flag, or behavior.
2. For each claim, find the code that would make it true. Read the current
   file. Do not rely on memory or on another document.
3. Record a difference only when you can cite both sides. Cite the document's
   path and line, and the code's path and line or the exact search that found
   nothing.
4. Sort each difference into one of three kinds:
   - **Not built**: the document describes something that the code does not
     contain.
   - **Changed on purpose**: the code went another way, and a record says why.
     The record can be a commit message, an issue, a code comment, or a newer
     document. Cite it.
   - **Changed without a record**: the code went another way, and you found
     no record of the reason.
5. Rate each difference High, Medium, or Low, with one sentence of reason.
   High means that work done from the document alone would fail. Low means
   that only a name or the wording is out of date.
6. Propose one action: change the code, correct the document, or keep the
   difference and record why. For a change made on purpose, do not propose
   a code change that undoes it.

## Report

List the differences by priority, High first. For each one, give the
kind, the two citations, the record (changes made on purpose only),
the priority reason, and the proposed action. If nothing differs, say so and
name what you checked. End with what you could not check, such as measured
numbers, runtime behavior, and links you did not follow.

Do not edit the document or the code. The user decides each action.
