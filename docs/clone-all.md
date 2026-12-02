# 一次下載 37 個外掛：指令包

換一個新專案、想立刻把今天這批外掛拉下來用時，有兩種方式。

## 方式一：複製貼上就好（不需要這份 repo）

一行指令，會建立 `claude-code-plugins/` 並把 37 個儲存庫全部抓下來，已經存在的會自動跳過，所以可以重複執行：

```bash
mkdir -p claude-code-plugins && cd claude-code-plugins && for r in rea grill_me_skills superpowers ecc andrej-karpathy-skills skills-1 ponytail agency-agents ui-ux-pro-max-skill graphify gstack taste-skill caveman agent-skills-1 claude-mem impeccable Agent-Reach archify Understand-Anything hyperframes career-ops OpenMontage ppt-master headroom last30days-skill diagram-design humanizer marketingskills i-have-adhd BMAD-METHOD obsidian-skills agent-browser codebase-memory-mcp skills-2 agent-skills-2 baoyu-skills Trail-Code; do [ -d "$r" ] || git clone --depth 1 https://github.com/jokersosmart/$r.git; done
```

想在別的目錄用，就先 `cd` 到那個專案再貼上。想抓原始上游而不是你的 Fork，把 `jokersosmart/` 改成對應的 owner（對照表見 [Fork 確認清單](fork-verification.md)）。

## 方式二：用腳本（功能多一點）

腳本在 [`scripts/clone-all.sh`](../scripts/clone-all.sh)，清單在 [`scripts/repos.txt`](../scripts/repos.txt)。

```bash
# 下載到 ./claude-code-plugins（預設）
./scripts/clone-all.sh

# 指定資料夾
./scripts/clone-all.sh ~/projects/my-plugins/vendor

# 抓原始上游專案
SOURCE=upstream ./scripts/clone-all.sh

# 完整 git 歷史（預設只抓最新一版，快很多、也小很多）
DEPTH=0 ./scripts/clone-all.sh

# 同時開 8 條連線
PARALLEL=8 ./scripts/clone-all.sh

# 先看會下載什麼，不真的執行
DRY_RUN=1 ./scripts/clone-all.sh
```

| 環境變數 | 預設 | 說明 |
| --- | --- | --- |
| `SOURCE` | `fork` | `fork` 抓你的 Fork，`upstream` 抓原始專案 |
| `DEPTH` | `1` | `1` 只抓最新一版；`0` 抓完整歷史 |
| `PARALLEL` | `4` | 同時下載的連線數 |
| `DRY_RUN` | `0` | 設 `1` 只印指令不執行 |
| `LIST` | `scripts/repos.txt` | 換成自己的清單檔，只抓其中幾個 |

腳本結束會印出「新下載 / 已存在 / 失敗」三種數量，失敗的會附上單獨重試的指令。

## 只想要其中幾個

複製 `scripts/repos.txt`，把不要的行刪掉，再用 `LIST` 指過去：

```bash
LIST=my-picks.txt ./scripts/clone-all.sh
```

清單格式是「目錄名稱 + Tab + Fork + Tab + 上游」，例如：

```
humanizer<TAB>jokersosmart/humanizer<TAB>blader/humanizer
```

（`<TAB>` 是真正的 Tab 字元，不是這幾個字母；從 `scripts/repos.txt` 複製一行來改最省事。）

## 實測數據

2026-12-02 用這份清單完整跑過一次（`PARALLEL=6`、`DEPTH=1`）：

- 37 個全部下載成功，0 失敗
- 耗時 57 秒
- 總大小約 3.8 GB（只抓最新一版）

最大的是 `codebase-memory-mcp`（約 1.7 GB），其次 `hyperframes`（296 MB）、`rea`（177 MB）、`ppt-master`（168 MB）、`OpenMontage`（165 MB）。如果只想先試用，建議先跳過 `codebase-memory-mcp`。若改用 `DEPTH=0` 抓完整歷史，總大小會明顯再往上。

## 幾個提醒

Fork 是建立當下的快照，上游之後的更新不會自動同步。要更新某一個，進資料夾 `git pull`，或在 GitHub 上按 Sync fork。`DEPTH=1` 的淺層複製一樣可以 `git pull`，只是看不到更早的歷史。

這些是外掛 / Skill 集合，各自有不同的安裝方式（複製到 `~/.claude/skills`、用 plugin marketplace、或照各 repo 的 README），下載下來不等於已經安裝，使用前看一下各自的說明。
