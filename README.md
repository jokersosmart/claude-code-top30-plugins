# GitHub 上星星最多的 30 個 Claude Code 外掛

把 @jasonxtsai（傑森所長）在 Instagram 上發布的 8 頁輪播整理成可搜尋、可複製、可再利用的資料集：30 個 Claude Code 外掛、5 個使用層、每個外掛一句話說明與一行安裝指令。

![總覽](images/slide-01.jpg)

## 快速開始：一次下載全部

不想一個一個點，直接在新專案貼這行，會把 37 個儲存庫全部抓下來（已存在的自動跳過，可以重複執行）：

```bash
mkdir -p claude-code-plugins && cd claude-code-plugins && for r in rea grill_me_skills superpowers ecc andrej-karpathy-skills skills-1 ponytail agency-agents ui-ux-pro-max-skill graphify gstack taste-skill caveman agent-skills-1 claude-mem impeccable Agent-Reach archify Understand-Anything hyperframes career-ops OpenMontage ppt-master headroom last30days-skill diagram-design humanizer marketingskills i-have-adhd BMAD-METHOD obsidian-skills agent-browser codebase-memory-mcp skills-2 agent-skills-2 baoyu-skills Trail-Code; do [ -d "$r" ] || git clone --depth 1 https://github.com/jokersosmart/$r.git; done
```

實測 37 個約 57 秒、3.8 GB。要抓原始上游、只挑幾個、或先預覽，見 [一次下載指令包](docs/clone-all.md)。

## 來源

| 項目 | 內容 |
| --- | --- |
| 原始貼文 | [instagram.com/p/DgZMVAeHQEC](https://www.instagram.com/p/DgZMVAeHQEC/) |
| 作者 | @jasonxtsai（傑森所長｜Jason Tsai） |
| 發布時間 | 2026-11-30 |
| 形式 | 8 頁圖文輪播 |
| 星數基準 | 作者於 2026-11-28 查詢 |
| 整理時間 | 2026-12-02 |

> 本儲存庫是內容整理，不是外掛作者。所有外掛的程式碼、授權與維護皆屬各自原作者；安裝前請自行確認來源與授權。星數為作者貼文中的數值，會隨時間變動，`data/plugins.json` 另附整理當日查得的即時星數供對照。

## 目錄結構

```
.
├── README.md                       # 本文件：30 個外掛的完整整理
├── images/                         # 貼文 8 頁原圖（1080×1350）
│   └── slide-01.jpg … slide-08.jpg
├── data/
│   ├── plugins.csv                 # 30 筆外掛資料（Excel 可直接開）
│   ├── pdf-lazy-pack-repos.csv     # PDF 懶人包引用的 11 個儲存庫與 Fork
│   ├── forks.csv                   # 29 個外掛的上游與 Fork 對照
│   ├── plugins.json                # 同資料的 JSON 版
│   └── caption.txt                 # 貼文說明文字原文
├── source/
│   └── instagram-post-extract.md   # 逐頁文字提取的原始版本
└── build_data.py                   # 由資料表產生 CSV／JSON 的腳本
```

## 五層架構

| 層 | 主題 | 外掛數 | 這層先裝哪一個 |
| --- | --- | --- | --- |
| 1 | 像資深工程師一樣寫程式 | 6 | Superpowers |
| 2 | 研究和理解 | 6 | Last 30 Days |
| 3 | 大專案、省額度 | 6 | Caveman |
| 4 | 設計和視覺 | 6 | UI UX Pro Max |
| 5 | 寫作和影片 | 6 | Skills（Anthropic 官方） |

---

## 第 1 層｜像資深工程師一樣寫程式

![第 1 層](images/slide-02.jpg)

| 外掛 | 星數 | 一句話 | 安裝位置 | GitHub |
| --- | --- | --- | --- | --- |
| **Superpowers** ⭐ | 32.8 萬 | 先規劃、會測試、會自己檢查 | Claude Code | [obra/superpowers](https://github.com/obra/superpowers) |
| **Matt Pocock Skills** | 33.4 萬 | 先拷問你的計畫，再邊寫邊測 | 終端機 | [mattpocock/skills](https://github.com/mattpocock/skills) |
| **ECC** | 31.2 萬 | 技能、記憶、安全，一次裝好 | 終端機 | [affaan-m/ECC](https://github.com/affaan-m/ECC) |
| **Karpathy Skills** | 23.6 萬 | 一份 CLAUDE.md，讓程式寫得更好 | Claude Code | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) |
| **Ponytail** | 20 萬 | 程式越少越好，最簡單的修法贏 | Claude Code | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) |
| **Agent Skills** | 12.1 萬 | 資深工程師的習慣，一步一步來 | Claude Code | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |

```bash
# Superpowers
/plugin install superpowers@claude-plugins-official

# Matt Pocock Skills
npx skills@latest add mattpocock/skills

# ECC
npx ecc-universal@2.2.3 setup

# Karpathy Skills
/plugin marketplace add multica-ai/andrej-karpathy-skills
/plugin install andrej-karpathy-skills@karpathy-skills

# Ponytail
/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail

# Agent Skills
/plugin marketplace add addyosmani/agent-skills
/plugin install agent-skills@addy-agent-skills
```

> **這層先裝：Superpowers** — 不用學寫程式，也能寫出更好的程式。

---

## 第 2 層｜研究和理解

![第 2 層](images/slide-03.jpg)

| 外掛 | 星數 | 一句話 | 安裝位置 | GitHub |
| --- | --- | --- | --- | --- |
| **REA** | 48.1 萬 | 拆給你看任何 App 實際上怎麼運作 | 終端機 | [morluto/rea](https://github.com/morluto/rea) |
| **Graphify** | 15.4 萬 | 把文件和程式變成一張地圖 | 終端機 | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) |
| **Agent Reach** | 11.5 萬 | 免費讀 X、Reddit、YouTube | Claude Code | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) |
| **Understand Anything** | 9.5 萬 | 用圖解釋任何一套程式碼 | Claude Code | [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) |
| **Career Ops** | 8.5 萬 | 拿你的履歷幫職缺打分數 | 終端機 | [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops) |
| **Last 30 Days** ⭐ | 7.6 萬 | 幫你查 Reddit、X、YouTube 等平台 | Claude Code | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) |

```bash
# REA
npx rea-agents setup

# Graphify
uv tool install graphifyy
graphify install

# Agent Reach（依官方 install.md 的說明安裝）
# https://raw.githubusercontent.com/Panniantong/Agent-Reach/main/docs/install.md

# Understand Anything
/plugin marketplace add Egonex-AI/Understand-Anything
/plugin install understand-anything

# Career Ops
npx @santifer/career-ops init

# Last 30 Days
/plugin marketplace add mvanhorn/last30days-skill
/plugin install last30days
```

> **這層先裝：Last 30 Days** — 看懂一個專案，或研究一個主題。

---

## 第 3 層｜大專案、省額度

![第 3 層](images/slide-04.jpg)

| 外掛 | 星數 | 一句話 | 安裝位置 | GitHub |
| --- | --- | --- | --- | --- |
| **gstack** | 14.3 萬 | 一個 CEO、設計師加品管團隊 | 終端機 | [garrytan/gstack](https://github.com/garrytan/gstack) |
| **Caveman** ⭐ | 12.3 萬 | 回答更短，用量更少 | Claude Code | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) |
| **Claude-Mem** | 12 萬 | 記得之前的對話 | 終端機 | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) |
| **Headroom** | 8.1 萬 | Claude 讀檔之前先把檔案壓小 | 終端機 | [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) |
| **GSD** | 6.4 萬 | 規劃大型專案，做到後面不會跑掉 | 終端機 | 未對應到公開儲存庫（見 opengsd.net） |
| **BMAD Method** | 5.6 萬 | 一整組敏捷開發的 AI 團隊 | 終端機 | [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) |

```bash
# gstack
git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git ~/.claude/skills/gstack
cd ~/.claude/skills/gstack && ./setup

# Caveman
/plugin marketplace add JuliusBrussee/caveman
/plugin install caveman@caveman

# Claude-Mem
npx claude-mem install

# Headroom
uv tool install --python 3.13 "headroom-ai[all]"

# GSD
npx @opengsd/gsd-core@latest

# BMAD Method
npx bmad-method install
```

> **這層先裝：Caveman** — 長任務少花一點用量。

---

## 第 4 層｜設計和視覺

![第 4 層](images/slide-05.jpg)

| 外掛 | 星數 | 一句話 | 安裝位置 | GitHub |
| --- | --- | --- | --- | --- |
| **UI UX Pro Max** ⭐ | 15.5 萬 | 用設計師的眼光做 App 和網站 | Claude Code | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| **Taste** | 12.2 萬 | 給 Claude 美術方向 | Claude Code | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) |
| **Archify** | 10.1 萬 | 把任何想法變成一張圖 | 終端機 | [tt-a1i/archify](https://github.com/tt-a1i/archify) |
| **Impeccable** | 11.8 萬 | 給 Claude 一套設計語言 | 終端機 | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) |
| **PPT Master** | 8.1 萬 | 真的能編輯的 PowerPoint 簡報 | 終端機 | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) |
| **Diagram Design** | 7.4 萬 | 乾淨、像雜誌的圖表 | Claude Code | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) |

```bash
# UI UX Pro Max
/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill
/plugin install ui-ux-pro-max@ui-ux-pro-max-skill

# Taste
/plugin marketplace add Leonxlnx/taste-skill
/plugin install taste-skill@taste-skill

# Archify
npx skills add tt-ai/archify -g

# Impeccable
npx impeccable install

# PPT Master
git clone https://github.com/hugohe3/ppt-master.git
cd ppt-master && pip install -r requirements.txt

# Diagram Design
/plugin marketplace add cathrynlavery/diagram-design
/plugin install diagram-design@diagram-design
```

> **這層先裝：UI UX Pro Max** — 網站、簡報、圖表都像有設計過。

---

## 第 5 層｜寫作和影片

![第 5 層](images/slide-06.jpg)

| 外掛 | 星數 | 一句話 | 安裝位置 | GitHub |
| --- | --- | --- | --- | --- |
| **Skills（Anthropic 官方）** ⭐ | 20.2 萬 | Word、Excel、PowerPoint 和 PDF | Claude Code | [anthropics/skills](https://github.com/anthropics/skills) |
| **OpenMontage** | 8.4 萬 | 一整間 AI 影片工作室 | 終端機 | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) |
| **HyperFrames** | 9.1 萬 | 把 HTML 變成影片 | 終端機 | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) |
| **Humanizer** | 7.4 萬 | 把文字裡的 AI 痕跡拿掉 | Claude Code | [blader/humanizer](https://github.com/blader/humanizer) |
| **I Have ADHD** | 6.3 萬 | 答案先講 | Claude Code | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) |
| **Marketing Skills** | 6.3 萬 | 文案、SEO、轉換率優化 | Claude Code | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) |

```bash
# Skills（Anthropic 官方）
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills

# OpenMontage
git clone https://github.com/calesthio/OpenMontage.git
cd OpenMontage && make setup

# HyperFrames
npx skills add heygen-com/hyperframes

# Humanizer
/plugin marketplace add blader/humanizer
/plugin install humanizer@humanizer

# I Have ADHD
/plugin marketplace add ayghri/i-have-adhd
/plugin install i-have-adhd@i-have-adhd

# Marketing Skills
/plugin marketplace add coreyhaines31/marketingskills
/plugin install marketing-skills@marketingskills
```

> **這層先裝：Skills** — Anthropic 官方出的，做文件、寫作、影片都能用。

---

## 從哪裡開始：先裝這兩個

![起步](images/slide-07.jpg)

最多人先裝的兩個。大概 3 分鐘，先確定整套能跑，再加別的。

**步驟 1：貼進 Claude Code，一次一行**

```bash
/plugin install superpowers@claude-plugins-official
/plugin marketplace add JuliusBrussee/caveman
/plugin install caveman@caveman
```

**步驟 2：重開 Claude Code**
輸入 `/exit`，再輸入 `claude`。外掛會在啟動時載入。

**步驟 3：給它們一件事做**

```text
/caveman
幫我在一個叫 cafe 的新資料夾裡，做一個咖啡店的一頁式網站。先規劃、寫測試，再做出來，最後給我看測試通過。
```

**你應該會看到：一份短短的計畫、一個測試，然後是網頁。**
回答都很短、很白話。如果還是又長又囉嗦，代表 Caveman 還沒開，重開再試一次。

---

## 貼文說明文字（原文）

> GitHub 上星星最多的 30 個 Claude Code 外掛，每個都附一行安裝指令。
>
> 按你要做的事分成 5 層：
> 像資深工程師一樣寫程式、研究和理解、大專案省額度、設計和視覺、寫作和影片。
> 每一層只推一個先裝的。
>
> 不知道從哪開始，先裝 Superpowers 和 Caveman，3 分鐘就能確定整套能跑。
>
> 想要 30 個的安裝指令、裝好怎麼確認、GitHub 連結，留言「外掛」，我傳給你。

作者在留言區以「留言『外掛』」做私訊引流，貼文本身沒有公開完整的確認步驟與原始連結；本儲存庫的 GitHub 連結是依安裝指令逐一回查補上的。

## 資料檔欄位說明（data/plugins.csv）

| 欄位 | 說明 |
| --- | --- |
| `id` | 1–30，依層與貼文順序 |
| `layer_no` / `layer` | 第幾層與層名 |
| `name` | 外掛名稱 |
| `stars_in_post` / `stars_in_post_num` | 貼文標示的星數（文字與數值） |
| `one_liner` | 貼文的一句話說明 |
| `install_target` | 貼進 Claude Code 或終端機 |
| `install_commands` | 安裝指令（多行以換行分隔） |
| `recommended_for_layer` | 該層作者推薦先裝者標 `yes` |
| `github_repo` / `github_url` | 回查到的公開儲存庫 |
| `stars_current` / `stars_checked_at` | 整理當日即時星數 |

## 已 Fork 到 jokersosmart 的儲存庫

29 個有公開儲存庫的外掛都已 Fork 到 [@jokersosmart](https://github.com/jokersosmart)（GSD 未找到公開儲存庫，僅有 npm 套件）。其中 13 個是先前就已存在的 Fork，16 個於 2026-12-02 建立；`skills-1`、`agent-skills-1`、`grill_me_skills` 是因為帳號內已有同名或先前 Fork 而產生的名稱。

| 外掛 | 上游儲存庫 | 我的 Fork | Fork 建立日 |
| --- | --- | --- | --- |
| Superpowers | [obra/superpowers](https://github.com/obra/superpowers) | [jokersosmart/superpowers](https://github.com/jokersosmart/superpowers) | 2026-06-18 |
| Matt Pocock Skills | [mattpocock/skills](https://github.com/mattpocock/skills) | [jokersosmart/grill_me_skills](https://github.com/jokersosmart/grill_me_skills) | 2026-07-23 |
| ECC | [affaan-m/ECC](https://github.com/affaan-m/ECC) | [jokersosmart/ecc](https://github.com/jokersosmart/ecc) | 2026-11-05 |
| Karpathy Skills | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | [jokersosmart/andrej-karpathy-skills](https://github.com/jokersosmart/andrej-karpathy-skills) | 2026-04-27 |
| Ponytail | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | [jokersosmart/ponytail](https://github.com/jokersosmart/ponytail) | 2026-12-02 |
| Agent Skills | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | [jokersosmart/agent-skills-1](https://github.com/jokersosmart/agent-skills-1) | 2026-12-02 |
| REA | [morluto/rea](https://github.com/morluto/rea) | [jokersosmart/rea](https://github.com/jokersosmart/rea) | 2026-10-11 |
| Graphify | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | [jokersosmart/graphify](https://github.com/jokersosmart/graphify) | 2026-04-10 |
| Agent Reach | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | [jokersosmart/Agent-Reach](https://github.com/jokersosmart/Agent-Reach) | 2026-12-02 |
| Understand Anything | [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) | [jokersosmart/Understand-Anything](https://github.com/jokersosmart/Understand-Anything) | 2026-12-02 |
| Career Ops | [career-ops-hq/career-ops](https://github.com/career-ops-hq/career-ops) | [jokersosmart/career-ops](https://github.com/jokersosmart/career-ops) | 2026-06-25 |
| Last 30 Days | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | [jokersosmart/last30days-skill](https://github.com/jokersosmart/last30days-skill) | 2026-12-02 |
| gstack | [garrytan/gstack](https://github.com/garrytan/gstack) | [jokersosmart/gstack](https://github.com/jokersosmart/gstack) | 2026-12-02 |
| Caveman | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | [jokersosmart/caveman](https://github.com/jokersosmart/caveman) | 2026-12-02 |
| Claude-Mem | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | [jokersosmart/claude-mem](https://github.com/jokersosmart/claude-mem) | 2026-12-02 |
| Headroom | [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) | [jokersosmart/headroom](https://github.com/jokersosmart/headroom) | 2026-12-02 |
| BMAD Method | [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | [jokersosmart/BMAD-METHOD](https://github.com/jokersosmart/BMAD-METHOD) | 2026-10-02 |
| UI UX Pro Max | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | [jokersosmart/ui-ux-pro-max-skill](https://github.com/jokersosmart/ui-ux-pro-max-skill) | 2026-12-02 |
| Taste | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | [jokersosmart/taste-skill](https://github.com/jokersosmart/taste-skill) | 2026-12-02 |
| Archify | [tt-a1i/archify](https://github.com/tt-a1i/archify) | [jokersosmart/archify](https://github.com/jokersosmart/archify) | 2026-08-28 |
| Impeccable | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | [jokersosmart/impeccable](https://github.com/jokersosmart/impeccable) | 2026-12-02 |
| PPT Master | [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | [jokersosmart/ppt-master](https://github.com/jokersosmart/ppt-master) | 2026-12-02 |
| Diagram Design | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | [jokersosmart/diagram-design](https://github.com/jokersosmart/diagram-design) | 2026-08-19 |
| Skills (Anthropic) | [anthropics/skills](https://github.com/anthropics/skills) | [jokersosmart/skills-1](https://github.com/jokersosmart/skills-1) | 2026-12-02 |
| OpenMontage | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | [jokersosmart/OpenMontage](https://github.com/jokersosmart/OpenMontage) | 2026-12-02 |
| HyperFrames | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | [jokersosmart/hyperframes](https://github.com/jokersosmart/hyperframes) | 2026-09-28 |
| Humanizer | [blader/humanizer](https://github.com/blader/humanizer) | [jokersosmart/humanizer](https://github.com/jokersosmart/humanizer) | 2026-12-02 |
| I Have ADHD | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | [jokersosmart/i-have-adhd](https://github.com/jokersosmart/i-have-adhd) | 2026-07-21 |
| Marketing Skills | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | [jokersosmart/marketingskills](https://github.com/jokersosmart/marketingskills) | 2026-11-29 |

完整對照（含 parent／source 欄位）見 [`data/forks.csv`](data/forks.csv)。

---

## 附錄：《AI 外掛懶人包》（PressPlay，2026 Q3）提到的 11 個儲存庫

另一份來源是 PressPlay 整理的 PDF《AI 外掛懶人包 · 30 個裝了就有感的 AI Skill》（2026 Q3，共 17 頁、5 群）。它收錄 30 個 Skill 條目，但只出自 11 個 GitHub 儲存庫，全部已 Fork 到 [@jokersosmart](https://github.com/jokersosmart)：其中 6 個與上一份 Instagram 清單重疊、5 個是這份 PDF 獨有（2026-12-02 新 Fork）。

| 儲存庫 | PDF 中對應的 Skill | 我的 Fork | Fork 建立日 |
| --- | --- | --- | --- |
| [anthropics/skills](https://github.com/anthropics/skills) | pdf、docx、xlsx、pptx、doc-coauthoring、internal-comms、frontend-design、canvas-design、brand-guidelines、theme-factory、web-artifacts-builder、skill-creator（官方整包 17 個） | [jokersosmart/skills-1](https://github.com/jokersosmart/skills-1) | 2026-12-02 |
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | Obsidian 筆記：Markdown、Canvas 心智圖、Bases 資料庫 | [jokersosmart/obsidian-skills](https://github.com/jokersosmart/obsidian-skills) | 2026-12-02 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | research、grilling（整包近 30 個） | [jokersosmart/grill_me_skills](https://github.com/jokersosmart/grill_me_skills) | 2026-07-23 |
| [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) | baoyu-translate 寶玉精翻 | [jokersosmart/baoyu-skills](https://github.com/jokersosmart/baoyu-skills) | 2026-12-02 |
| [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | agent-browser 讓 AI 真的開瀏覽器動手 | [jokersosmart/agent-browser](https://github.com/jokersosmart/agent-browser) | 2026-12-02 |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | seo-audit、content-strategy、copywriting、ad-creative、marketing-psychology、lead-magnets | [jokersosmart/marketingskills](https://github.com/jokersosmart/marketingskills) | 2026-11-29 |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | web-design-guidelines 網頁介面體檢 | [jokersosmart/agent-skills-2](https://github.com/jokersosmart/agent-skills-2) | 2026-12-02 |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | ui-ux-pro-max | [jokersosmart/ui-ux-pro-max-skill](https://github.com/jokersosmart/ui-ux-pro-max-skill) | 2026-12-02 |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | design-taste-frontend、high-end-visual-design | [jokersosmart/taste-skill](https://github.com/jokersosmart/taste-skill) | 2026-12-02 |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | find-skills | [jokersosmart/skills-2](https://github.com/jokersosmart/skills-2) | 2026-12-02 |
| [obra/superpowers](https://github.com/obra/superpowers) | 14 個專案流程 Skill（腦力激盪到程式碼審查） | [jokersosmart/superpowers](https://github.com/jokersosmart/superpowers) | 2026-06-18 |

30 條的完整安裝清單（Skill 名稱、用途、複製即用的安裝指令）見 **[docs/ai-skill-lazy-pack-30.md](docs/ai-skill-lazy-pack-30.md)**，結構化資料見 [`data/pdf-lazy-pack-skills.csv`](data/pdf-lazy-pack-skills.csv)。

PDF 本身未收錄在本儲存庫（著作權屬 PressPlay），這裡只整理它引用的開源專案；對照資料見 [`data/pdf-lazy-pack-repos.csv`](data/pdf-lazy-pack-repos.csv)。

---

## 其他來源：GitHub 上爆紅的四個 AI Agent 工具（Reel）

[@aistart_up](https://www.instagram.com/aistart_up/) 的短影音整理了 4 個 AI agent 工具，已逐一對回 GitHub 專案並 Fork：Graft（現名 trailhq/Trail-Code）、Agency Agents、Codebase Memory MCP、OpenMontage。完整整理與安裝指令見 **[docs/ai-agent-tools-4.md](docs/ai-agent-tools-4.md)**，結構化資料見 [`data/instagram-reel-ai-agent-tools.csv`](data/instagram-reel-ai-agent-tools.csv)。

---

## 延伸文件

| 文件 | 內容 |
| --- | --- |
| [coach：盤問技能](https://github.com/jokersosmart/coach) | 可自用也可分享的追問技能，六條規則、開場三行、決策紀錄、停損條件 |
| [coach 與 grill-me 對照](docs/coach-vs-grilling.md) | 規則、產物、觸發、適用情境的逐項比較，附流程圖 |
| [用 76 個思考習慣讀 grill-me](docs/grilling-by-my-habits.md) | 十二個習慣的對照、六個缺口、三個張力、照習慣的三條改造 |
| [用 76 個思考習慣讀 coach](docs/coach-by-my-habits.md) | 十六個習慣、七個缺口、三個張力、跟 grill-me 誰贏 |
| [流程對照：自由發揮與 coach](docs/flow-comparison.md) | 把 37 個外掛整理用 coach 七步重走一遍，比較成本、留痕與範圍控制 |
| [Grilling 變體對照](docs/grilling-variants.md) | 九個變體的設計空間、五個設計賭注、五種情境的可遷移性檢查 |
| [Grilling 深入拆解](docs/grilling-deep-dive.md) | 五條規則逐條拆、寫作手法反推、工作流位置圖、自製追問技能範本、限制與驗收清單 |
| [Superpowers 與 Grilling 拆解](docs/superpowers-vs-grilling.md) | 兩包外掛的核心、機制與檔案級拆解，含流程鏈圖、決策樹圖、八軸對照與兩個動手實驗 |
| [儲存庫總表](docs/repos-master-list.md) | 今天三份來源提到的 37 個儲存庫，去重後依星數排序，附跨來源重複分析 |
| [Fork 確認清單](docs/fork-verification.md) | 37 個逐一比對 Fork 結果（37/37 已 Fork）與對應的 Fork 名稱 |
| [一次下載指令包](docs/clone-all.md) | 一行指令、腳本用法、實測速度與大小 |
| [30 條 Skill 安裝清單](docs/ai-skill-lazy-pack-30.md) | PDF 懶人包 30 條 Skill 的安裝 prompt |
| [四個 AI Agent 工具](docs/ai-agent-tools-4.md) | Reel 提到的四個工具整理 |

## 授權

整理內容（表格、說明、腳本）以 CC BY 4.0 釋出；貼文原圖與原始文字之著作權屬 @jasonxtsai，此處僅作引用與備份，各外掛的程式碼與授權則屬其個別作者。
