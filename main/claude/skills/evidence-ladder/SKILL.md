---
name: evidence-ladder
description: |
  Establish that a technical claim is true — pick the cheapest sufficient level of evidence, avoid circular proof, calibrate instruments before trusting them, and record conclusions at the right durability.
  觸發：「這個結論可靠嗎」「怎麼證明」「測試夠不夠」「我推導出 X」、下結論前的自我檢查、要把量測數字寫進文件、發現先前結論可能有誤。
  不觸發：例行實作沒有爭議的結論、單純跑既有 gate、程式碼審查流程本身（用該專案的 review skill）。
disable-model-invocation: true
---

# Evidence Ladder for Claude

Read and follow the [shared instructions](shared-instructions.md) completely
before acting. This wrapper only makes Claude's invocation policy explicit: the
user runs it with `/evidence-ladder`. The shared file remains the authoritative
workflow.
