# Hook 系統

Hook 是這個 harness 把「規則」變成「機制」的地方. 契約用文字告訴模型該怎麼做, hook
則是不依賴模型記性, 每次都會跑的確定性檢查. 核心分工只有一句: **需要判斷的交給模型,
能機械判定的交給 hook** (方法論見 [playbook](engineering-playbook.md) 第 3, 5 節).

實際掛載設定在 [`main/claude/settings.json`](../main/claude/settings.json), 逐一部署到
`~/.claude/hooks/`; 真相源永遠是 source checkout, 不是 HOME.

## 兩種 hook, 兩種失敗模式

Hook 的「失敗模式」是它自己出錯時會怎樣. 這在設計時就選定:

- **Fail-open (診斷型)**: 本身故障時放行, 絕不阻塞正常工作. 它們只記錄與提醒, 不做
  攔截. 診斷工具壞掉不該讓你無法工作.
- **Fail-closed (gate 型)**: 在狹窄且明確的條件下**主動攔截** (回傳 exit 2, 訊息送回模型).
  只有真正「寧可擋住也不要放過」的情況才配得上 fail-closed.

預設是 fail-open. fail-closed 是刻意的例外, 目前七個有界 gate, 每個都只在很窄的條件下攔截.

兩類講的是**不同的故障**: fail-open 是「hook 自己壞掉時放行」, fail-closed 是「條件成立時
主動攔」. 多數 gate 在條件評估不了時也擋: 套件跑不起來, 版本讀不到, 目標指不出來都擋.
例外如下. `verifier-quota` 自己的 state 壞掉時放行, 因為預算護欄不該為了自己的記帳拒絕
派工. `managed-target-guard` 讀不到 manifest 時放行, 並在 stderr 說明. 另外, 讀 payload 的
閘在 payload 解不開時一律放行 (見[這個閘等於沒有的條件](#什麼條件下這個閘等於沒有)).
分類看的是哪一種故障, 不是有沒有 `return 2`.

## 逐一說明

### Fail-closed gate (會攔截)

| Hook | 事件 | 只在什麼條件攔截 | 逃生口 |
|---|---|---|---|
| [commit-test-gate](../main/claude/hooks/commit-test-gate.py) | PreToolUse[Bash] | 指令含 `git commit` 且目標 repo 的測試套件為紅 (或逾時). 套件是 repo 根目錄下含 `test_*.py` 的 `.claude/tests/` 或 `main/claude/tests/`; 兩者都沒有的 repo 不受影響. 「含」與「目標」怎麼判定見[下一節](#怎麼認出一個-commit-以及它-commit-到哪裡) | `AGENT_SKIP_TEST_GATE=1` 前綴 (用於刻意提交紅狀態) |
| [push-consent-gate](../main/claude/hooks/push-consent-gate.py) | PreToolUse[Bash] | 指令任一段是 `git push` (含 `-C`, 絕對路徑, force, dry-run) 而使用者沒有在 30 分鐘內放行; 或指令本身碰到放行用的 sentinel (助理不得自己放行). 已知誤擋: heredoc 裡的 commit 訊息提到 push 也會被擋, 改用 `git commit -F <檔案>`. 2026-12-16 試過讓 heredoc 內文算文字, 三輪檢查各找到新的繞過, 所以不放寬. 2026-09-06 加: 一次 push 的同意被讀成持續授權, 連續五次未經同意 push, 提醒沒有擋住, 所以改成閘 | 使用者在 prompt 打 `! touch ~/.claude/telemetry/push-consent-armed` 放行**一次**, 下一個 push 用掉它 |
| [leaf-redispatch](../main/claude/hooks/leaf-redispatch.py) | PreToolUse[Agent] | caller `agent_type` 非空, 亦即 leaf 嘗試再派工 | 回到 main session 派工 |
| [runtime-guard](../main/claude/hooks/runtime-guard.py) `--gate` | PreToolUse[Agent] | 派工受限 reviewer (verifier/plan-verifier/security-reviewer) 但 CLI 版本過舊或未知, 無法保證唯讀邊界 | 升級 CLI 重開 session, 或改在 main session 做 |
| [verifier-quota](../main/claude/hooks/verifier-quota.py) | PreToolUse[Agent] | 同一 top-level task (以 prompt 為界) 派第二個 outcome verifier. **只認 Claude 的 `verifier`**, 而 2026-09-14 收掉 bridge 之後 outcome verifier 只剩這一種拼法. **只有它自己狀態健康時會攔**: state 不可寫時兩個 verifier 都放行 (實測). 它是預算護欄不是安全邊界 | `AGENT_ALLOW_SECOND_VERIFIER=1` (確實是新任務時) |
| [managed-target-guard](../main/claude/hooks/managed-target-guard.py) | PreToolUse[Write\|Edit\|NotebookEdit] | 寫入 manifest **整份**託管的 HOME 檔案 (兩欄列), 或 `INSTALLED.txt` 點名的共用 skill. 字面路徑與 symlink 解析後的路徑都比對, 因為 `~/.claude/skills/<name>` 是指向 `~/.agents/skills/<name>` 的連結. 三欄的 merge 列**不擋** (`settings.json` 與 `.agents/skills` 其餘部分含機器狀態, 本來就該就地改). 讀不到 manifest 時放行並在 stderr 說明 —— 條件評估不了就不該代答 | 改 checkout 裡的來源, 再 `scripts/sync.sh --apply` |
| [githooks/pre-commit](../main/claude/githooks/pre-commit) | Git pre-commit | 本 repo 走 git hook 路徑的 commit 且套件為紅 (或逾時). 這是 shell 的另一側: git 已經在動手了, 不必從文字推測目標, 所以 wrapper script, 名為 `git` 的 function, PATH 覆蓋都涵蓋 | `AGENT_SKIP_TEST_GATE=1`, `--no-verify` |

commit 的兩道閘是互補而非取代. Bash gate 涵蓋「agent 在**任何** repo 的 commit, 執行前」; pre-commit 涵蓋「**這個** repo 走 git hook 路徑的 commit, 不管指令怎麼拼」. 判斷本體 (套件集合, 直譯器下限, 300 秒預算, 訊息措辭) 只有一份, 由 pre-commit 匯入 commit-test-gate 共用. 安裝方式是 repo-local 的 `core.hooksPath`: `sync.sh` 呼叫 `scripts/install-git-hooks.sh` 設定, `git config --unset core.hooksPath` 即可還原. 已被別的工具 (husky 之類) 佔用時不覆寫, 改為報錯, 並讓 sync 以非零狀態結束. git 只允許一個 hooks 目錄, 怎麼串要人決定. 其他 clone 沒跑過 sync, 就沒有這道閘.

**client-side 關不掉的殘餘**: `--no-verify`, `-c core.hooksPath=…`, `commit-tree` 都能讓
git 不跑 hook; 藏進 wrapper script 後外層指令看不出痕跡, Bash gate 也攔不到. 本機沒有機制能
關掉這段, 真正關得掉的是 server-side (CI, protected branch) — 這就是 enforcement 分層不停在
pre-commit 的原因.

### 怎麼認出一個 commit, 以及它 commit 到哪裡

Bash 側那一格判的不是字串相等, 所以拆開講. 兩個問題要分別答得出來.

**這是不是 commit.** hook 比對四份副本:

- 原字串;
- 去掉引號與反斜線後的版本;
- 去掉展開段 (`$VAR`, `${...}`, `$(...)`, 反引號) 後的版本;
- 把讀得到的值代回去後的版本.

所以下面這幾種寫法都算命中:

- `g'i't com''mit`
- 用續行把字拆開
- `g${E}it com${E}mit`
- `G=git; $G commit`

子命令本身來自展開時 (`git $C`), 另以結構判定為疑似 commit, 與值讀不讀得到無關.

**它 commit 到哪個 repo.** 目標同樣要指得出來. 下列都算目標來源: cwd, `git -C`, `--git-dir`,
`--work-tree`, `cd` 與 `pushd` 的運算元, 以及指令自己設的 `GIT_DIR=` 與 `GIT_WORK_TREE=`.
解析規則三條:

- 沒加引號的路徑在分隔符收尾, 路徑前的選項先跳過 (`cd /repo; git commit` 與 `cd -- /repo`
  都指 `/repo`).
- `$R`, `~` 與萬用字元先解析.
- 絕對路徑指不到目錄時就以此為由擋下, 不放行.

執行檔與參數雙雙來自展開 (`$G $C`), 或是交給 `eval`, `sh -c` 或直譯器 (例如 heredoc) 的不可讀字串, 一樣當成 commit:
跑目標 repo 的套件, 紅了就擋. 代價是 `$EDITOR "$FILE"` 在有套件的 repo 每次都先跑一次套件,
套件紅時被擋.

**文字層到此為止.** 不帶 `commit` 字樣的 wrapper 由 pre-commit 那一側 (Git argv 邊界) 接手.
settings 的前置過濾 (一個 `case`, 比對 `commit`, `git`, `$` 與反引號) 做不到上面這些判定,
所以改成「字串裡有展開就一律交給 hook 判斷」.

### Fail-open (只記錄/提醒)

| Hook | 事件 | 做什麼 |
|---|---|---|
| [delegation-audit](../main/claude/hooks/delegation-audit.py) | SubagentStart/Stop | 記錄派工起訖, 偵測 leaf 再派 leaf 的違規 |
| [experience-pending](../main/claude/hooks/experience-pending.py) | SubagentStart/Stop | 暫存 role, 時間, token 與路由, 供 QC 後寫入 ledger |
| [weekly-integrity](../main/claude/hooks/weekly-integrity.py) | SessionStart | 每週一次檢查 source/HOME 漂移 (`CLAUDE_CONFIG_DIR` 指向 Orca profile 時也查 profile, 見 [setup](setup.md)), pins, delegation alarm, ledger 狀態, 以及供應商注入的 prompt 區塊有沒有變 (`scripts/prompt-bundle-report`, 只在**移動時**出聲); 覆蓋不完整即列 finding. 節流戳記是 `~/.claude/telemetry/.integrity-last-run`, 且只在檢查全部跑完才前進; 剛部署完想立刻驗就刪掉它, 下次開 session 即重跑 |
| [runtime-guard](../main/claude/hooks/runtime-guard.py) (無 `--gate`) | SessionStart | 版本不足時先警告, 讓使用者在派工前就知道 reviewer 會被擋 |
| [compact-reseed](../main/claude/hooks/compact-reseed.py) | SessionStart[compact] | 壓縮後注入一句提醒, 要求重新申報目標, 進行中決策與未決項. PreCompact 無法塑造摘要, 所以這件事只能落在壓縮**之後**這一刻 |

## 每個閘的推翻條件

一道關不起來的閘會誘人相信一個假保證; 一道**沒有人知道什麼時候該拿掉**的閘則一直收租.
所以七個有界 gate 各寫一條: 什麼觀察會讓它該被移除或降級成提醒. 寫不出來的那個閘,
問題不在文件而在它本來就沒有停止條件.

由 `test_deployment.GateRefutationTests` 釘住條數與可觀察性 (不釘措辭). 教訓借自 ECC: 一個沒有測試讓它
過期的 `last_verified_at` 欄位只是裝飾 (見 [ecc-survey](research/ecc-survey.md) 的 D3). 這裡最需要過期條件
的是閘, 不是每週被機器驗的 manifest. 閘每次匹配的工具呼叫都在收費.

- **commit-test-gate** — 連續 20 次 `git commit` 裡超過一半帶 `AGENT_SKIP_TEST_GATE=1` 前綴.
  那時它擋下的不是紅狀態而是流程, 逃生口已經變成正常路徑; 該問的是套件為什麼常紅.
- **push-consent-gate** — 連續 90 天, denial log 沒有任何 `push-consent-gate` 攔截, 包括助理
  自己碰放行 sentinel, 而且期滿時一次刻意的 `git push --dry-run` 仍被它攔下. 放行的 push 不留
  紀錄, 所以只能數攔截; 那次刻意觸發是為了分清「沒有人違規」與「閘已經死了」.
  它 2026-09-06 才從提醒升成閘, 理由是提醒沒擋住連續五次未經同意的 push; 上面那個觀察成立
  就表示升級的前提消失, 該退回提醒.
- **leaf-redispatch** — client 本身開始保證單層派工. 觀察方法: 刻意讓一個 leaf 嘗試派工,
  這道閘還沒出手, client 就已經拒絕.
  那時它是永遠不會觸發的死碼, 而死碼比沒有碼更糟: 它讓人以為有一道防線.
- **runtime-guard `--gate`** — reviewer 的唯讀邊界改由 frontmatter allowlist 單獨保證,
  不再依賴 CLI 版本. 版本檢查那時沒有對象.
- **verifier-quota** — 自 2026-08-20 起累積 10 次 `verifier` 派工, 而這道閘從未攔過任何一次.
  派工數以 `~/.claude/telemetry/delegation.jsonl` 裡 `agent_type` 為 `verifier` 的
  `SubagentStart` 列計算. 2026-12-15 時是 8 次, 照每月約 2 次估計, 2027-01 前後會到. 期間內
  設過 `AGENT_ALLOW_SECOND_VERIFIER=1` 就不算數, 因為覆寫在記錄之前就放行. 有沒有設過, 只能從
  `settings.json` 的 `env` 與使用者的說法確認. 只攔不放的閘只有
  攔下時才改變行為, 所以這表示拿掉它在那段期間不會改變任何結果. 被擋的第二個 verifier 不會
  留下結論, 所以「它有沒有給出不同結論」量不到. **它本來就是預算護欄不是安全邊界.**
- **managed-target-guard** — 部署改成不可寫 (唯讀掛載, 或 HOME 那一份是指回 checkout 的 symlink).
  寫入託管檔這條路本身消失, 閘就沒有邊界要守.
- **githooks/pre-commit** — server 端的檢查 (protected branch 加上必要的 CI) 覆蓋每一條
  commit 路徑, 而且擋在變更進入主幹之前.
  在那之前, 它守住文字層看不到的那一段 (wrapper script, 名為 `git` 的 function, PATH 覆蓋).
  而 `--no-verify` 與 `-c core.hooksPath=` 仍然繞得過去; 它從來不是無條件的.

**五支 fail-open hook 不在這裡**, 因為它們不攔截: 沒有「誤擋」可觀察, 它們的停止條件是
「沒有人讀它產生的東西」, 那是另一種量法.

### 什麼條件下這個閘等於沒有

推翻條件說的是「什麼觀察會讓它該被拿掉」. 這一節說另一件事: **它還在, 但已經不做事了**,
而且不會有人發現. 這蒸餾自 ECC 對 Windows observer 的宣告. 那支背景觀察者在 Windows 上啟動,
回報成功, 然後被 Job Object 殺掉. 所以「設定成開啟」在那個平台上等於沒有 (見
[ecc-survey](research/ecc-survey.md) 的 C7).

本 repo 沒有平台維度的等價物 (七個閘都是 Python, 都跑得起來), 但有一個更貼身的:

**讀 payload 的六個閘 (pre-commit 以外) 全部在 payload 解不開時靜默放行.** 那是刻意的: 「malformed input: never break
unrelated tool calls」. 但後果是 **client 改一次 payload 形狀, 六個閘同時變啞, 而套件不會
變紅**. 因為 pipe-test 用的是我們自己寫的合成 payload, 它保持舊形狀.

| 閘 | 什麼時候等於沒有 | 會不會有人知道 |
|---|---|---|
| `commit-test-gate` | payload 非 JSON; `tool_name` 不是 Bash; 指令字串裡看不出 commit | 不會 |
| `githooks/pre-commit` | 這個 clone 沒跑過 `sync.sh`, 所以 `core.hooksPath` 沒設 | 不會 —— 其他 clone 預設就沒有這道閘 |
| `push-consent-gate` | payload 非 JSON; `tool_name` 不是 Bash | 不會 |
| `leaf-redispatch` | payload 非 JSON; **或載體欄位 `agent_type` 不再送達** | **會** —— `CARRIER_VALIDATED_ON` 記著上次真派工驗證的版本, `weekly-integrity` 逾期會叫 |
| `runtime-guard --gate` | payload 非 JSON. 版本讀不到時它**擋**而不是放行, 所以那一條不算 | 不會 |
| `verifier-quota` | payload 非 JSON; 沒有 `prompt_id`; 自己的 state 不可寫 | `prompt_id` 那條**會** —— 連續 3 次以上, `weekly-integrity` 會報 |
| `managed-target-guard` | payload 非 JSON; **manifest 讀不到** | manifest 那條**會** —— 它放行時寫 stderr 說明 |

**七格裡只有一格整格有人會知道**: `leaf-redispatch`, 因為那個載體真的消失過一次, 代價付過了
才裝上戳章. `managed-target-guard` 只有 manifest 那一條會被發現, `verifier-quota` 只有缺 `prompt_id` 那一條會. `githooks/pre-commit` 那格
靠的是每個 clone 都跑過 `sync.sh`. 其餘三格 (`commit-test-gate`, `push-consent-gate`,
`runtime-guard --gate`) 與那兩格的 payload 條件, 都假設 payload 形狀不會變, 而這個假設沒有檢查.
`verifier-quota` 的 state 不可寫跟 payload 無關, 同樣沒有人會發現.

**不現在補的理由**: 補法只有一種 —— 每個閘各做一次真實觸發並記下當時的 client 版本, 也就是
`CARRIER_VALIDATED_ON` 那套. 那是七次真實派工/提交/推送, 而其中兩次 (push, commit) 會動到
這台機器的狀態. 值不值得取決於 payload 形狀多常變, 而那個數字現在是「二十個 release 內動過
一次」—— 一次, 而且被抓到了.

**推翻條件**: payload 形狀第二次改變, 或任何一個閘被發現靜默放行了它該擋的東西. 那時要裝的
是七個戳章, 不是七道新閘. 發現的方法: 每 90 天重新觀察部署目標時, 記下每個閘最後一次真實
攔截是哪一天, 寫在 `scripts/deployment-verification.tsv` 的 `.claude/hooks` 列.
以前會攔的閘久沒有攔截, 就是第一個警訊.

## Hook 讀的環境開關

上面 fail-closed 表的「逃生口」欄只列了**攔截時**用得到的那幾個. 這一節列**全部** —— 因為
`main/claude/hooks/*.py` 讀而這份文件沒寫的開關, 操作者沒有辦法發現它存在, 而它可能正是
攔截訊息叫他去設的那一個.

由 `test_deployment.HookEnvDocumentationTests` 雙向釘住: 程式讀了這裡沒寫的會紅, 這裡寫了
程式已經不帶的也會紅. 蒸餾自 ECC 的 `tests/ci/gateguard-env-documented.test.js`
(勘查見 [ecc-survey](research/ecc-survey.md) 的 B15), 形狀借用, 沒有借任何一個位元組.

| 開關 | 誰讀 | 做什麼 | 預設 |
|---|---|---|---|
| `AGENT_SKIP_TEST_GATE=1` | [commit-test-gate](../main/claude/hooks/commit-test-gate.py), [githooks/pre-commit](../main/claude/githooks/pre-commit) | 放行一次刻意的紅狀態提交. Bash 側**不讀環境**: 它比對指令字面的前綴, 所以正規化不會讓它更容易被解除. git 側從環境讀它, 因為 `AGENT_SKIP_TEST_GATE=1 git commit` 這個前綴會把它放進 git 的環境 | 無 |
| `AGENT_ALLOW_SECOND_VERIFIER=1` | [verifier-quota](../main/claude/hooks/verifier-quota.py) | 同一 prompt 內放行第二個 outcome verifier | 無 |
| `AGENT_HARNESS_PYTHON` | [commit-test-gate](../main/claude/hooks/commit-test-gate.py) | 指定跑套件用的直譯器, 跳過搜尋. **攔截訊息會指名它**, 所以它必須在這裡查得到 | 依序試 `sys.executable` 與內建清單 |
| `AGENT_HARNESS_REPO` | [managed-target-guard](../main/claude/hooks/managed-target-guard.py), [weekly-integrity](../main/claude/hooks/weekly-integrity.py) | 指定來源 checkout 的位置: 閘拿哪一份 manifest 判斷「託管」, 週檢拿哪一份比對部署漂移 | 讀 `~/.agents/skills/.agent-harness-source` 標記 |
| `AGENT_RUNTIME_VERSION` | [weekly-integrity](../main/claude/hooks/weekly-integrity.py) | 直接指定 runtime 版本, 不跑子行程去問. **設了它, 版本漂移就報不出來** | 實際探測 |
| `AGENT_DENIAL_LOG` | [denial_log](../main/claude/hooks/denial_log.py) | 拒絕紀錄要寫去哪. 套件用它避免寫進開發者本機那一份 | `~/.claude/telemetry/denials.jsonl` |
| `AGENT_EXPERIENCE_PENDING` | [experience-pending](../main/claude/hooks/experience-pending.py), [weekly-integrity](../main/claude/hooks/weekly-integrity.py) | 暫存檔位置 | `~/.agents/telemetry/experience-pending.jsonl` |
| `AGENT_EXPERIENCE_LEDGER` | experience-pending, [weekly-integrity](../main/claude/hooks/weekly-integrity.py) | ledger 位置 | `~/.agents/telemetry/experience.jsonl` |
| `AGENT_EXPERIENCE_LOG_BIN` | experience-pending | 寫入 ledger 的程式 | `~/.agents/skills/experience-ledger/scripts/experience-log` |
| `AGENT_EXPERIENCE_SWEEP_REFUSALS` | experience-pending, [weekly-integrity](../main/claude/hooks/weekly-integrity.py) | session 結束補記被拒時的原因 | `~/.agents/telemetry/experience-sweep-refusals.jsonl` |

後四個主要給套件與 replay 用, 但它們**照樣列在這裡**. 一個只在測試裡出現的覆寫, 仍然是這台
機器上確實會被讀的東西. 「它只有測試在用」是註解該說的話, 不是省略它的理由.

## 為什麼 hook 值得信任: 三關驗證

hook 的價值不在「有掛」, 而在「真的擋得住」. 抓不到蓄意錯誤的 hook 等於不存在. 所以每個
gate 都用合成 stdin 做 pipe-test, 把正常, 該攔截, 防繞過三種輸入都跑過, 並釘進測試:

- no-write roles 的 frontmatter, settings 與 hook inventory 由 `test_roles.py` 確認沒有任何
  Bash 表面, 連退場的 `readonly-bash.py` 也斷言不存在.
- `verifier-quota` 與 gate-line 錨定都有對應的機械測試, 見 `test_mechanisms.py`.

Hook 建置規範 (真實目錄先證明可跑 → 合成 pipe-test → `jq` 驗設定 → 失敗訊息回到模型 →
保持秒級 → 新 session 驗載入) 與測試案例規範見 [playbook 第 5 節](engineering-playbook.md#5-驗證迴路).

## 攔截了就要留痕 (2026-08-08 起)

六個 gate 會留下拒絕紀錄, 攔截時各寫一行到 `~/.claude/telemetry/denials.jsonl`, 由共用的
[denial_log](../main/claude/hooks/denial_log.py) 負責. 欄位是 `gate`, 短代碼 `reason` 與
時間; 有 payload 的再帶 session, agent_type 與 tool_name. 每個閘還會加上自己的細節欄位, 例如
`suite`, `targets`, `caller`. `commit-test-gate` 的列沒有 session 與 agent_type: 它記錄時不帶 payload, 而 `githooks/pre-commit` 共用同一段程式, 所以 git 側的攔截也記在
`commit-test-gate` 名下. 用代碼而不是散文, 是為了讓「連續擋幾次」數得出來而不必去 parse
給人看的訊息.

加這件事是因為 2026-08-08 想回答「閘多常擋人」時只能考古 transcript, 而前三次都測錯
(過程在 [landing-log-earlier](research/landing-log-earlier.md)). `delegation.jsonl` 記派工起訖, 先前沒有對應的拒絕紀錄.

三件刻意不做的事:

- **不是 gate, 也不是門檻.** [denial-report](../scripts/denial-report.py) 會讀它, 但只報
  不決定: 沒有門檻, 沒有非零 exit. 先前查過「連續三次就升級」這個想法. 實測發現, 跨過門檻
  的幾乎都是 commit-test-gate 的紅套件重試, 那是機制在運作. 要不要有門檻, 得先有這份資料
  才談得起 (見[研究摘要方向 5](research/README.md#待辦方向)).
- **記錄失敗絕不影響攔截.** `record` 吞掉所有例外, 連 import 失敗也有 fallback; 測試直接
  把 telemetry 路徑佔成檔案, 斷言 gate 仍然回 exit 2. gate 對它的條件 fail-closed,
  對它的簿記 fail-open, 兩者不能對調.
- **不記內容.** 只留 payload 的識別欄位 (session, agent_type, tool_name), 不留指令本身.
  例外是 `push-consent-gate`: 它留下指令的前 200 字, 用來分辨誤擋.

`scripts/denial-report.py` 按 gate, reason 與日期彙總; `python3
~/.claude/hooks/denial_log.py --tail 20` 印最近幾筆原始列.

### 拒絕訊息衰減 (2026-09-08 起)

同一個閘在同一 session 連續攔截時, 前三次發完整訊息, 之後改成單行並帶本 session 的序號.
理由不是版面: **近乎相同的多行攔截區塊會在 context window 裡累積, 拉高模型掉進退化重複
迴圈的機率.** 這是 ECC #2142 的機轉描述 (勘查見 [ecc-survey](research/ecc-survey.md) 的 B4).
我們只借形狀, 沒有借任何一個位元組, 也沒有借它的效果數字 (它沒發表).

「前三次完整」這個門檻在落地前量過 (`scripts/denial-report.py`, 2026-09-08): 最長連續攔截是
`commit-test-gate` 18 次, `managed-target-guard` 5 次. 兩者都會越過三次.

只有**訊息完全靜態**的閘會衰減, 目前只有 `managed-target-guard` 接上了衰減. `commit-test-gate` 不衰減, 兩個理由各自成立. 它的訊息帶著
失敗套件的十五行尾巴, 套件變了, 訊息就變. 而它記錄時不帶 payload, 兩側都沒有 session
可以計數.

序號由 `denial_log.record()` 回傳, 而**它算不出來時 (沒有 session, 或紀錄讀不到) 一律發完整
訊息**. 簿記是 fail-open 的, 所以簿記壞掉只能讓訊息變吵, 不能讓它變安靜 —— 反過來就是拿
「記錄失敗」換掉一次該讓人看懂的攔截.

### 沒人讀的儀器不會告訴你它壞了 (2026-08-20)

這份紀錄蓋好後十二天沒人讀, 期間長到 35,856 列, 只有 3 列是真的. 其餘是套件執行 fail-closed gate 時,
寫進開發者本機的. 修法不是讓 gate 判斷「我在測試中」, 因為 fail-closed 的 hook 不該因自認在測試而走另一條
分支. 修法是環境變數 `AGENT_DENIAL_LOG`, 由 [`tests/support.py`](../main/claude/tests/support.py) 設一次.
「套件不寫這台機器的紀錄」是整個套件的性質, 不靠 40 個呼叫點各自記得. 2026-08-20 之前的列是混的;
`denial-report.py` 把它們單獨數出來, 而不是過濾掉.

## 這套設計的邊界

- Hook 只做**能機械判定**的事. 需要判斷的事, 例如「這個平行派工是否踩到同一份可寫檔案」, 刻意
  不做成 gate. 關不起來的 gate 會誘人相信一個假保證; 那正是[派工生命週期](dispatch-lifecycle.md)
  裡「artifact 所有權仍屬判斷」的由來.
- Hook 是本機單機防線. 重要規則不能只靠單機 hook, enforcement 分層是
  `Claude hook → pre-commit → CI → monitoring`, 攔截點依序變晚 ([playbook 第 9 節](engineering-playbook.md#9-enforcement-層級與-bootstrap)).
- **能力邊界, 不解析 shell**: no-write roles 根本不給 Bash, 而不是給了 Bash 再解析指令判斷
  唯讀 (那條路是已退場的 `readonly-bash.py`). 需要執行命令的驗證留在 main session, 而 main
  自行跑的命令只能算中間證據, 不能取代獨立 verdict.
- **safety 先於 budget**: PreToolUse[Agent] 依序跑 `leaf-redispatch`, `runtime-guard`,
  `verifier-quota`: 先拒絕 leaf orchestration, 再評估版本安全邊界, 最後才算 verifier 額度.
- reviewer 唯讀邊界是兩層合力: frontmatter **allowlist** (只放行列出的工具, 所以會變更狀態的
  MCP 工具都不在其中), `runtime-guard` (版本不足就擋派工). 用 allowlist 而非 denylist 的理由
  就在這裡: denylist 對沒列到的 MCP 工具會預設放行.
