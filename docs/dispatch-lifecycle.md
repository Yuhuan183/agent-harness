# 派工生命週期與驗證

派工的規則散在幾個地方, 各司其職: `baton-dispatch` 管形狀與 QC, `provider-routing`
管路由與 fallback, `experience-ledger` 管記帳. 這份文件把它們串成一條可驗證的鏈. 它涵蓋
一次派工從解析路由到寫進 ledger 的過程: 中間每個狀態由哪個東西承載, 可以用什麼命令驗,
以及哪些推論不成立. 派工前的兩個條件, Plan readiness 與 discovery 的讀取範圍, 也在這裡.

維護這個 harness 時, 這裡是「怎麼確認派工管理沒有破洞」的入口.

## 五個狀態與各自的承載物

每個狀態都要有實體承載, 不能只是散文約定. 沒有承載欄位的規則就無法驗證.

| 狀態 | 承載物 | 怎麼看 |
|---|---|---|
| resolved | resolver 的 JSON 輸出 | `model-routing resolve --role <role>` |
| launched | `dispatch_id` (`<session>:<agent>`) | `~/.agents/telemetry/experience-pending.jsonl` 的 `SubagentStart` 列, 由 `experience-pending.py` hook 寫; 沒有 hook 的派工者由 `experience-stage --start` 自己寫 |
| running | 同一個 id 有 `SubagentStart` 而沒有 `SubagentStop` | 同一個 pending 檔 |
| collected | leaf 跑完的 `SubagentStop` 列 | 同一個 pending 檔; 沒有 hook 的派工者由 `experience-stage --stop` 寫. main 的 QC 結論不在這裡, 在 logged 那列的 `outcome` |
| logged | ledger 一列 schema-3 記錄 | `~/.agents/telemetry/experience.jsonl`, 由 `experience-log --from-pending` 寫; `experience-report` 讀它 |

`[LEAF_DISPATCH]` 與 `[LEAF_RESULT]` 兩行紀錄只給人看, 不是承載物 (見下方第三條規則).

漏掉任一個承載物, 該狀態就只能靠自述. 這正是 2026-07-26 兩個 finding 的共同形狀.

### 沒有 hook 的派工者自己寫承載物

Claude 的 Start 與 Stop 兩筆 stub 由 SubagentStart/Stop hook 落. 沒有這種 hook 的派工路徑, launched 與
collected 就沒有承載物. 漏記的 outcome 沒進 ledger, 也沒有東西知道它存在過. 漏記不是隨機的:
難做或失敗的派工最容易被放掉, 所以 cohort 會偏向成功樣本. 這一節原本為 2026-09-14 之前的
native Codex 而寫. 留著它, 是因為它擋的是「有承載物沒有 hook」這個形狀, 不是某一個 provider.

```bash
~/.agents/skills/experience-ledger/scripts/experience-stage --start --role executor
~/.agents/skills/experience-ledger/scripts/experience-stage --stop --dispatch-id <id>
```

`--start` 印出的 dispatch id 就是兩個固定記錄與 ledger 共用的那一個; 重複 stage 同一個
id 會被拒絕. 沒跑起來的用 `--cancel` 退掉, 跑過的一律記帳 (含 `failed`).
`weekly-integrity` 現在同時讀 staged launch: 超過一天而 ledger 沒有對應 id 的 launch
會持續告警, 直到補記或 `--cancel`.

這是受管 wrapper, 不是 hook: 忘記 `--start` 就照樣沒有承載物. 它擋的是「派了, 跑完,
忘了記帳」, 不是「整條工具鏈都繞過去」; 後者要等該 runtime 提供 dispatch 事件.

## Plan readiness 與 discovery ownership

大型工作先切成兩種單位, 分開審:

- **program envelope**: 共用的目標與約束. 先審這一個.
- **execution slice**: 可以單獨核准的執行段. 每一段自己寫出所屬的 envelope, 前置條件,
  擁有者, rollback 與驗收方式; envelope 過了以後, 一次只審下一段.

每個 readiness unit 都要有一個穩定的 ID. `plan-verifier` 回 `REVISE` 時必須附上 `Blocker`,
`Evidence`, `Minimum revision` 與 `Acceptance check`. 同一個 ID 自動修訂兩次就停下, 把選項
交還使用者; 不能把上限當成 `READY`. 涉及安全的單位, 在第一次 readiness review 之前要先做完
唯讀 security review. 每個 finding 與它的處置都要寫進 Plan.

Readiness 的承載物是帶穩定 ID 的 Plan 或 brief, 加上那一次 `plan-verifier` 輸出. 兩次修訂
由 main 對同一個 ID 的輸出自己數, 不是 hook 的跨 prompt 額度. 沒有 ID, 只換一個 ID, 或把
一段拆成好看的兩段, 都不能重設共用的 blocker.

平行 discovery 在啟動前先劃分讀取範圍: 哪些歸 main, 哪些歸各個 agent. 一個 agent 正在讀的
範圍暫時排他, 要重疊就得先取消或改派它. 同一批 agent 連續啟動, 全部收回來之後才做跨面向的
整合 (cross-surface synthesis). 這是避免重複讀與錯誤整合的擁有權邊界, 不是多派一次工的理由.

## 不成立的推論

**派工者說的 route ≠ 實際跑的 route.** 手打的值會記成 `route_source: explicit`. 那個詞描述
「怎麼傳進來」, 不描述「有多可信」. Codex 自己會把套用的 thread settings 寫進 rollout. 那才是
provider 記錄的證據, 也就是機器可驗的遙測, 不是 agent 自述.

`experience-log --from-pending` 會從該次派工的 rollout 讀出 model 與 effort. Claude 走向 Codex
的派工在 2026-09-14 退場, 這段遙測則照當時的保留規則留著 (見[驗證清單](#驗證清單)最後一段):

- 沒宣告 → 用證據填, 記為 `route_source: rollout-verified`
- 宣告且相符 → 同樣記為 `rollout-verified`
- 宣告但矛盾 → **拒絕寫入**, 當作 routing violation 浮出來
- rollout 無法唯一鎖定 (同時間窗有多個) → 不填, 不背書, 記 `telemetry_warning`

`--profile` 仍然由呼叫端提供: 那是 harness 的標籤, provider 端沒有對應物.

Claude 側跑同一條規則, 用自己的證據 (2026-07-29). subagent transcript 每個 assistant turn
都帶 `message.model`, pending hook 在算 token 的同一趟讀出它. `experience-log` 拿它對照
resolver 解出的 pin; 同一家族才記 `transcript-verified`. route 只寫家族 (`claude-sonnet`),
哪一代由 CLI 決定. 實際跑的 id 另記在 `observed_model` (2026-09-30 起). 家族對不上就是路由
違規, 照樣拒絕. 一份 transcript 出現兩個 model, 就什麼都不背書. effort 在 Claude 沒有
provider 記錄, 所以紀錄裡的 effort 是 pin 背書, 不是實測; `check-pins` 確認 pin 與 profile
一致. 派工時用 Agent 的 `effort` 參數覆寫, Claude Code 會把它寫進 subagent 的 `meta.json`.
pending hook 讀出它, `experience-log` 就記這個值而不是 pin, 手打的 `--effort` 和它不符就拒絕
(2026-12-16 起; 之前覆寫會被記成 pin). 這仍是請求的紀錄, 不是實測. `provider-routing` 照樣要求
除了刻意抽樣以外不要覆寫.

## 三條派工規則, 一條擋得住, 兩條擋不住

**「每個 top-level task 至多一個 outcome verifier」現在有機制托底, 但托底的單位是
prompt, 不是 task.** 承載欄位是 payload 的 `prompt_id`; 同一個 prompt 內第二次派 `verifier`
直接 exit 2. top-level task 是判斷邊界, 不是欄位, 而 `prompt_id` 只是最接近的代理. 所以
**跨 prompt 的同一個任務會拿到新的額度**: 少擋, 不誤擋. 要真正 per-task, 得有 orchestrator
帶進 payload 的穩定 task id. runtime 目前沒有, 所以把缺口攤開講. hook 只數
`subagent_type` 為 `verifier` 的派工, `plan-verifier` 不計. 真的是新任務, 就設
`AGENT_ALLOW_SECOND_VERIFIER=1`. hook 從它自己的行程環境讀這個變數, Agent 工具沒有地方帶它. payload 沒有 `prompt_id` 時放行並附註. 這是預算護欄,
不是安全邊界; 讀不到承載欄位時, 不該盲目拒絕.

**「一個 writable artifact 一個 owner」仍然是判斷, 沒有機制.** 這是刻意的:
`baton-dispatch` 本來就允許對不相交表面平行派工, 而 hook 無法可靠得知每個 leaf 的可寫
範圍, 所以「同時有兩個 writer」不等於違規. 做成 gate 只會得到一個關不起來的機制 — 正是
這個 repo 反覆抓到的那種缺陷. 請在派工前自己確認可寫範圍不相交.

**第三條: `[LEAF_DISPATCH]` / `[LEAF_RESULT]` 兩行紀錄也沒有機制, 而這一條容易誤讀.**
契約寫的是「每次派工與 QC 之後各報一行固定格式紀錄」, 語氣是 must. 但 tests 之外, 沒有任何
hook 或腳本解析它們. **被檢查的是 ledger 那一列, 不是這兩行.** 契約同一句的後半「then log the
outcome with `experience-ledger`」才是耐久載體; 它有 schema, 也有拒絕重複與拒絕早記的守衛.

分清楚的實際差別: 兩行紀錄寫給讀的人看, 漏掉不會有東西變紅. ledger 漏掉, 會在
`weekly-integrity` 的對帳裡浮出來. 所以「沒發那兩行」是紀律問題, 「沒記 ledger」是可偵測的缺口.
沒有任何文件宣稱前者有閘. 這一段只是為了讓 must 的語氣不被讀成「有東西在擋」.

## 四種 `route_source` 的強度

由強到弱, 寫在 [metrics](../main/.agents/skills/experience-ledger/references/metrics.md):

- `rollout-verified` — model/effort 與 Codex 自己的 rollout 相符
- `transcript-verified` — Claude transcript 記的 model 與 pin 相符
- `resolver-assumed` — 由 resolver 從 alias 推得; alias 一旦升版就不能當已驗證
- `explicit` — 派工者宣告, 沒有東西對照過. **是主張, 不是證據**

**只有前兩個 (provider 自己記下來的) 能改變路由** (`core.DECISION_ROUTE_SOURCES`);
其餘照樣進 ledger 與 `ineligible_n`, 但不進 cohort. 2026-07-29 收緊: 在那之前
`explicit` 也算數, 打錯的 route 就能推著後續路由往沒跑過的 model 走.

## 驗證清單

改動派工管理相關的東西之後, 在 repo 根目錄跑這些:

```bash
main/.agents/scripts/python3-run -m unittest discover -s main/claude/tests          # 全套; 下面兩個是重點
main/.agents/scripts/python3-run -m unittest discover -s main/claude/tests -k BridgeRouteEvidence
main/.agents/scripts/python3-run -m unittest discover -s main/claude/tests -k ClaudeRouteEvidence
```

`BridgeRouteEvidenceTests` 與 `ClaudeRouteEvidenceTests` 釘住兩側的路由證據鏈
(含矛盾必須被拒, 未經證實的主張不得改變路由). 前者的名字留著 bridge 兩個字, 因為它釘的是
讀 Codex rollout 那條證據路徑. 2026-09-14 收掉的是 Claude 走向 Codex 的派工路由, 不是這段遙測.

## 這份文件不管的事

派工該不該發, 怎麼拆, QC 怎麼做 → `baton-dispatch`. provider 怎麼選, fallback 怎麼跳,
verifier 什麼時候該出動 → `provider-routing`. 指標定義與 revision 門檻 →
`experience-ledger` 的 metrics. 這裡只管狀態, 承載物, 驗證, 以及派工前的 readiness 與 discovery
範圍.
