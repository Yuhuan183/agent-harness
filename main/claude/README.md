# `.claude/` — Claude Code Harness 契約

> 專案全貌與跨平台資料流見[根 README](../../README.md); 方法, 研究與部署指引見
> [docs/README.md](../../docs/README.md).

可跨機器共用的 Claude Code/Cowork 配置, 回寫到 `~/.claude/`. Git 僅保存規則與可攜機制;
憑證, 對話紀錄, 遙測, 快取, MCP 執行狀態與機器路徑皆留在本機.
套用到全域: 專案根 `scripts/sync.sh`.

## 內容索引

| 路徑 | 職責 |
|---|---|
| `CLAUDE.contract.md` | Claude Code 執行契約源檔 (部署為 `~/.claude/CLAUDE.md`; 改名避免本 repo 內 session 重複載入); 僅主 agent 使用的精簡協調規則 |
| `agents/` | 七個自足的 Claude leaf roles; model 與 effort 由 active deployment preset 的 frontmatter pins 決定 |
| `skills/` | 依需求載入的工作流源檔 (部署為 `~/.claude/skills/<name>`); 哪一支放哪裡見[下一節](#skills-的三種佈局) |
| `settings.json` | Hooks, 最小唯讀 allowlist 與介面設定; 不指定主模型, effort 或 fallback. plugin 一律屬本機自理, enable 寫 `settings.local.json` (不入庫, sync 不覆蓋) |
| `examples/headroom-mcp.legacy.json` | 舊版 MCP 宣告範例, 僅供不支援 Headroom installer 的環境參考; 一般安裝使用 `headroom mcp install --agent claude --proxy-url http://127.0.0.1:8787` |
| `hooks/`, `scripts/`, `sh/` | 監控, 用量診斷, 路由檢核 (`scripts/model-routing`), 執行版本防護, 紅測試 commit 閘 (`hooks/commit-test-gate.py` 配 `githooks/pre-commit`, 逃生口 `AGENT_SKIP_TEST_GATE=1`; `--no-verify`/`-c core.hooksPath=…` 這類自行停用 hook 的殘餘留給 CI) 與 statusline |
| `prompts/` | Claude App 與 Cowork 可直接貼用的配置 |
| `tests/` | 不需額外相依套件的契約與機制測試 |

`projects/`, `telemetry/`, `plugins/`, 快取, 憑證與使用中的 `$HOME/.claude.json` 都是本機執行狀態, 不屬於可攜契約. 跨 agent 共用知識 (如 Headroom runtime) 在 `../.agents/`.

### `skills/` 的三種佈局

改名部署的理由同 `CLAUDE.contract.md`: Claude Code 會掃巢狀 `.claude/skills/`, 同名時本 repo
內會列兩份, 載兩次.

| 佈局 | 是哪幾支 | 為什麼 |
|---|---|---|
| 本端自有 | `baton-dispatch`, `provider-routing` | 只有 Claude 端用得到 |
| 整個目錄 symlink 到 `../.agents/skills/` | `readable-zh-tw`, `experience-ledger`, `evidence-debugging`, `test-first-change`, `technical-writing` | 兩端共用同一份本體 |
| 本端薄目錄 | `headroom-protocol`, `task-observer`, `doc-drift`, `evidence-ladder` | 自有 `SKILL.md` 帶 `disable-model-invocation` (`headroom-protocol` 為 `false`; `task-observer` 自 2026-09-30 為 `true`, 只能用 `/task-observer` 叫, 說明不再常駐; `doc-drift` 自 2026-12-15 起同為 `true`, 用 `/doc-drift` 叫; `evidence-ladder` 自 2026-12-29 起同為 `true`, 用 `/evidence-ladder` 叫), 共用本體以 `shared-instructions.md` symlink 引用 —— 共用 body 帶不了那一行 |

兩件附註. `task-observer` 自 2026-09-30 起, 只在你用 `/task-observer` 叫它時記錄或回顧改善觀察.
每個 skill 目錄都有 `ATTRIBUTION.md`: 蒸餾來的寫來源, pin 與授權, 自有的寫
`**Origin**: this repository` (`evidence-ladder` 是使用者自撰, 屬後者).

## 路由

主模型與 effort 由使用者選擇; H/X 是建議組合, 不會自動切換. Role routing 與 verifier 觸發條件收斂在
`skills/provider-routing/`, 按需載入. Claude 三個 profile 是 session/deployment preset, 不是
per-dispatch override. 要切換時, 在 source checkout 用
`scripts/model-routing activate-profile --profile <name>` 一次更新全部 frontmatter pins, review 後
透過根目錄 `scripts/sync.sh --apply` 部署, 再開新 session. 該工具另提供 `validate`/`resolve`/
`check-pins`; 每週 integrity 會自動比對部署與 source 漂移. 路由只寫模型家族 (`claude-opus`), 世代
由 CLI 的別名決定, 世代更替不算漂移. 實際跑的 id 記在 ledger 的 `observed_model`, 資料來源只有一份.

## 初始設定

1. `plan-verifier`, `security-reviewer` 與 `verifier` 需要 Claude Code 2.1.207 以上版本.
2. 新機器僅在 `$HOME/.claude` 不存在時直接套用; 若已存在則合併而非取代, 不得取代憑證或本機狀態; 回滾靠 git 重新部署.
3. Headroom 生命週期與升級流程見 `../.agents/docs/headroom-runtime.md`; base URL 為 machine-local, 不得寫進 tracked `settings.json`.
4. `rtk` 需另行安裝 (macOS: `brew install rtk`); 未安裝時 hook 採 fail-open.
5. 修改 settings/agents/skills/prompts 後, 開新 session 才能可靠載入.

## 驗證

從 repo 根目錄執行:

```bash
main/.agents/scripts/python3-run -m unittest discover -s main/claude/tests -v
main/claude/scripts/usage-report --days 7
main/claude/scripts/usage-report --days 7 --by-session --top 20
jq empty main/claude/settings.json main/claude/examples/headroom-mcp.legacy.json
sh -n main/claude/sh/statusline.sh && git diff --check
```
