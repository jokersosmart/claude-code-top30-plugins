# AI 外掛懶人包：30 個 Skill 安裝清單

把 PressPlay《AI 外掛懶人包 · 30 個裝了就有感的 AI Skill》（2026 Q3）的 30 個條目整理成可勾選的清單。每一條都有 Skill 名稱、用途、來源與可直接複製的安裝指令；30 條其實只出自 11 個 GitHub 儲存庫，全部已 Fork 到 [@jokersosmart](https://github.com/jokersosmart)，對照見 [`data/pdf-lazy-pack-repos.csv`](../data/pdf-lazy-pack-repos.csv)。

> 安裝指令為 `npx skills add <repo> --skill "<skill>" -g`，需要 Claude Code、Cursor 這類 AI agent 才能用；標「社群」的由第三方維護，裝上後會以你 AI 工具的完整權限執行，建議先看過內容再裝。

## 怎麼用這份清單

1. 想一次補齊常用能力：直接跳到[第 5 群](#05-github-熱門-skill-合集3-個)，把三個整包指令貼給 AI。
2. 只缺某一塊：在對應群組找到那一條，複製「安裝指令」或「安裝 prompt」。
3. 裝完想確認：請 AI 列出已載入的 skill，或看各專案 README 的驗證方式。

## 一眼看全 30 個

| # | 名稱 | Skill | 來源 | 用途 |
| --- | --- | --- | --- | --- |
| 01 | PDF 全能救星 | `pdf` | 官方 | 合併、拆頁、轉向、填表單、加浮水印，掃描檔 OCR 成可搜尋文字，全程在本機處理 |
| 02 | Word / Excel 自動生成 | `docx / xlsx` | 官方 | 把會議記錄排成正式 Word 報告，或把訂單資料整理成帶公式與樞紐分析的 Excel |
| 03 | PPT 自動生成 | `pptx` | 官方 | 丟大綱或一段文字，直接生出排版好的簡報檔 |
| 04 | 文件共筆助手 | `doc-coauthoring` | 官方 | 寫提案、規格書、決策紀錄時，帶著你補齊背景、一輪一輪修稿，最後檢查讀者讀不讀得懂 |
| 05 | Obsidian 筆記術 | `obsidian-skills` | 社群 | 把雜亂想法整理成 Obsidian 筆記、Canvas 心智圖與 Bases 資料庫，也能把網頁清乾淨存成筆記 |
| 06 | 內部溝通文件 | `internal-comms` | 官方 | 週報、專案進度、公司公告、FAQ、事故報告，照 3P（進度／計畫／問題）格式產出 |
| 07 | 資料查證研究員 | `research` | 社群 | 找第一手資料查證後整理成附出處的筆記檔，降低 AI 隨口編答案的風險 |
| 08 | 寶玉精翻 | `baoyu-translate` | 社群 | 快翻／一般／精翻三種模式，可帶自訂詞彙表讓專有名詞整篇統一 |
| 09 | AI 代開瀏覽器 | `agent-browser` | 社群 | 讓 AI 真的開瀏覽器開網頁、填表單、按按鈕、截圖、抓資料，也能操作桌面程式 |
| 10 | SEO 健檢 | `seo-audit` | 社群 | 從標題描述、頁面速度、索引爬取錯誤到站內結構列出問題，並排出先修順序 |
| 11 | 內容策略規劃 | `content-strategy` | 社群 | 決定該產出哪些內容、把題目歸成主題群、排編輯行事曆、定內容支柱 |
| 12 | 網站文案 | `copywriting` | 社群 | 寫或改首頁、活動頁、定價頁的說服性文字：主標、副標、首屏、價值主張、CTA |
| 13 | 廣告素材量產 | `ad-creative` | 社群 | 一次產出大量廣告標題與描述，支援 Google、Meta、LinkedIn 格式與素材測試規劃 |
| 14 | 行銷心理學 | `marketing-psychology` | 社群 | 把定錨、社會認同、稀缺、損失趨避、框架效應套進行銷與文案檢視 |
| 15 | 名單誘餌設計 | `lead-magnets` | 社群 | 設計換得到 email 名單的免費資源：送什麼、怎麼包裝、到達頁怎麼寫 |
| 16 | 網頁前端設計 | `frontend-design` | 官方 | 不寫前端也能做出排版與互動到位、有質感的頁面或後台介面 |
| 17 | 網頁介面體檢 | `web-design-guidelines` | 社群 | 用 Vercel 的網頁介面準則逐項審查你的頁面，包含無障礙與使用體驗 |
| 18 | UI/UX Pro MAX | `ui-ux-pro-max` | 社群 | 照設計準則把版面、配色、間距、字級一次調到位，不用憑感覺試 |
| 19 | 不像模板的前端 | `design-taste-frontend` | 社群 | 先判斷該走哪個設計方向，再做出不像套模板的介面；改版時會先做一次體檢 |
| 20 | 高級感視覺 | `high-end-visual-design` | 社群 | 把高階設計公司的字體、間距、陰影、卡片結構與動態寫成規則，擋掉廉價預設值 |
| 21 | 海報與圖稿 | `canvas-design` | 官方 | 直接產出 png 或 pdf 的海報、社群圖、靜態平面稿 |
| 22 | 品牌規範套用 | `brand-guidelines` | 官方 | 把一整套品牌色與字體規範套到簡報、文件、網頁，維持視覺一致 |
| 23 | 一鍵換主題 | `theme-factory` | 官方 | 內建 10 套主題，一句話套到已做好的簡報、文件或網頁，也能當場生新主題 |
| 24 | 互動網頁生成 | `web-artifacts-builder` | 官方 | 用 React、Tailwind、shadcn/ui 做出有狀態、可多頁切換的小應用 |
| 25 | Skill Creator | `skill-creator` | 官方 | 把你自己的工作流程或專業知識打包成可重複使用的 Skill |
| 26 | Find Skills | `find-skills` | 社群 | 直接問 AI 幫你搜出符合需求的 Skill 與安裝方式 |
| 27 | 拷問我（Grill Me） | `grilling` | 社群 | 把你的計畫丟給 AI 一路追問，挖出沒想到的風險與漏洞 |
| 28 | Anthropic 官方 Skill 合集 | `anthropics/skills（整包 17 個）` | 官方 | 官方維護的整包：PDF、Word、Excel、簡報、設計、網頁、造 Skill 一次補齊 |
| 29 | Superpowers | `obra/superpowers（14 個流程 Skill）` | 社群 | 從腦力激盪、寫計畫、測試驅動開發、系統化除錯到程式碼審查的一整套工作方法 |
| 30 | Matt Pocock | `mattpocock/skills（近 30 個）` | 社群 | Total TypeScript 作者自用的工作環境：發想、拆規格、查資料、專案交接 |

## 01 辦公室日常（9 個）

把最花時間的例行工作交給 AI：文件、簡報、筆記、查證、瀏覽器操作

### 01 PDF 全能救星

- **Skill**：`pdf`
- **來源**：官方 — [anthropics/skills](https://github.com/anthropics/skills)（你的 Fork：[jokersosmart/skills-1](https://github.com/jokersosmart/skills-1)）
- **用途**：合併、拆頁、轉向、填表單、加浮水印，掃描檔 OCR 成可搜尋文字，全程在本機處理
- **安裝**：

```bash
npx skills add "anthropics/skills" --skill "pdf" -g
```

### 02 Word / Excel 自動生成

- **Skill**：`docx / xlsx`
- **來源**：官方 — [anthropics/skills](https://github.com/anthropics/skills)（你的 Fork：[jokersosmart/skills-1](https://github.com/jokersosmart/skills-1)）
- **用途**：把會議記錄排成正式 Word 報告，或把訂單資料整理成帶公式與樞紐分析的 Excel
- **安裝**：

```bash
npx skills add "anthropics/skills" --skill "docx" -g
npx skills add "anthropics/skills" --skill "xlsx" -g
```

### 03 PPT 自動生成

- **Skill**：`pptx`
- **來源**：官方 — [anthropics/skills](https://github.com/anthropics/skills)（你的 Fork：[jokersosmart/skills-1](https://github.com/jokersosmart/skills-1)）
- **用途**：丟大綱或一段文字，直接生出排版好的簡報檔
- **安裝**：

```bash
npx skills add "anthropics/skills" --skill "pptx" -g
```

### 04 文件共筆助手

- **Skill**：`doc-coauthoring`
- **來源**：官方 — [anthropics/skills](https://github.com/anthropics/skills)（你的 Fork：[jokersosmart/skills-1](https://github.com/jokersosmart/skills-1)）
- **用途**：寫提案、規格書、決策紀錄時，帶著你補齊背景、一輪一輪修稿，最後檢查讀者讀不讀得懂
- **安裝**：

```bash
npx skills add "anthropics/skills" --skill "doc-coauthoring" -g
```

### 05 Obsidian 筆記術

- **Skill**：`obsidian-skills`
- **來源**：社群 — [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills)（你的 Fork：[jokersosmart/obsidian-skills](https://github.com/jokersosmart/obsidian-skills)）
- **用途**：把雜亂想法整理成 Obsidian 筆記、Canvas 心智圖與 Bases 資料庫，也能把網頁清乾淨存成筆記
- **安裝**：

```bash
npx skills add "kepano/obsidian-skills" -g
```

### 06 內部溝通文件

- **Skill**：`internal-comms`
- **來源**：官方 — [anthropics/skills](https://github.com/anthropics/skills)（你的 Fork：[jokersosmart/skills-1](https://github.com/jokersosmart/skills-1)）
- **用途**：週報、專案進度、公司公告、FAQ、事故報告，照 3P（進度／計畫／問題）格式產出
- **安裝**：

```bash
npx skills add "anthropics/skills" --skill "internal-comms" -g
```

### 07 資料查證研究員

- **Skill**：`research`
- **來源**：社群 — [mattpocock/skills](https://github.com/mattpocock/skills)（你的 Fork：[jokersosmart/grill_me_skills](https://github.com/jokersosmart/grill_me_skills)）
- **用途**：找第一手資料查證後整理成附出處的筆記檔，降低 AI 隨口編答案的風險
- **安裝**：

```bash
npx skills add "mattpocock/skills" --skill "research" -g
```

### 08 寶玉精翻

- **Skill**：`baoyu-translate`
- **來源**：社群 — [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills)（你的 Fork：[jokersosmart/baoyu-skills](https://github.com/jokersosmart/baoyu-skills)）
- **用途**：快翻／一般／精翻三種模式，可帶自訂詞彙表讓專有名詞整篇統一
- **安裝**：

```bash
npx skills add "jimliu/baoyu-skills" --skill "baoyu-translate" -g
```

### 09 AI 代開瀏覽器

- **Skill**：`agent-browser`
- **來源**：社群 — [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser)（你的 Fork：[jokersosmart/agent-browser](https://github.com/jokersosmart/agent-browser)）
- **用途**：讓 AI 真的開瀏覽器開網頁、填表單、按按鈕、截圖、抓資料，也能操作桌面程式
- **安裝**：

```bash
npx skills add "vercel-labs/agent-browser" -g
```

## 02 行銷與文案（6 個）

從想題目、寫文案到投廣告，一路交給 AI

### 10 SEO 健檢

- **Skill**：`seo-audit`
- **來源**：社群 — [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)（你的 Fork：[jokersosmart/marketingskills](https://github.com/jokersosmart/marketingskills)）
- **用途**：從標題描述、頁面速度、索引爬取錯誤到站內結構列出問題，並排出先修順序
- **安裝**：

```bash
npx skills add "coreyhaines31/marketingskills" --skill "seo-audit" -g
```

### 11 內容策略規劃

- **Skill**：`content-strategy`
- **來源**：社群 — [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)（你的 Fork：[jokersosmart/marketingskills](https://github.com/jokersosmart/marketingskills)）
- **用途**：決定該產出哪些內容、把題目歸成主題群、排編輯行事曆、定內容支柱
- **安裝**：

```bash
npx skills add "coreyhaines31/marketingskills" --skill "content-strategy" -g
```

### 12 網站文案

- **Skill**：`copywriting`
- **來源**：社群 — [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)（你的 Fork：[jokersosmart/marketingskills](https://github.com/jokersosmart/marketingskills)）
- **用途**：寫或改首頁、活動頁、定價頁的說服性文字：主標、副標、首屏、價值主張、CTA
- **安裝**：

```bash
npx skills add "coreyhaines31/marketingskills" --skill "copywriting" -g
```

### 13 廣告素材量產

- **Skill**：`ad-creative`
- **來源**：社群 — [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)（你的 Fork：[jokersosmart/marketingskills](https://github.com/jokersosmart/marketingskills)）
- **用途**：一次產出大量廣告標題與描述，支援 Google、Meta、LinkedIn 格式與素材測試規劃
- **安裝**：

```bash
npx skills add "coreyhaines31/marketingskills" --skill "ad-creative" -g
```

### 14 行銷心理學

- **Skill**：`marketing-psychology`
- **來源**：社群 — [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)（你的 Fork：[jokersosmart/marketingskills](https://github.com/jokersosmart/marketingskills)）
- **用途**：把定錨、社會認同、稀缺、損失趨避、框架效應套進行銷與文案檢視
- **安裝**：

```bash
npx skills add "coreyhaines31/marketingskills" --skill "marketing-psychology" -g
```

### 15 名單誘餌設計

- **Skill**：`lead-magnets`
- **來源**：社群 — [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)（你的 Fork：[jokersosmart/marketingskills](https://github.com/jokersosmart/marketingskills)）
- **用途**：設計換得到 email 名單的免費資源：送什麼、怎麼包裝、到達頁怎麼寫
- **安裝**：

```bash
npx skills add "coreyhaines31/marketingskills" --skill "lead-magnets" -g
```

## 03 設計與視覺（8 個）

讓 AI 做出來的東西不再一看就廉價

### 16 網頁前端設計

- **Skill**：`frontend-design`
- **來源**：官方 — [anthropics/skills](https://github.com/anthropics/skills)（你的 Fork：[jokersosmart/skills-1](https://github.com/jokersosmart/skills-1)）
- **用途**：不寫前端也能做出排版與互動到位、有質感的頁面或後台介面
- **安裝**：

```bash
npx skills add "anthropics/skills" --skill "frontend-design" -g
```

### 17 網頁介面體檢

- **Skill**：`web-design-guidelines`
- **來源**：社群 — [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)（你的 Fork：[jokersosmart/agent-skills-2](https://github.com/jokersosmart/agent-skills-2)）
- **用途**：用 Vercel 的網頁介面準則逐項審查你的頁面，包含無障礙與使用體驗
- **安裝**：

```bash
npx skills add "vercel-labs/agent-skills" --skill "web-design-guidelines" -g
```

### 18 UI/UX Pro MAX

- **Skill**：`ui-ux-pro-max`
- **來源**：社群 — [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)（你的 Fork：[jokersosmart/ui-ux-pro-max-skill](https://github.com/jokersosmart/ui-ux-pro-max-skill)）
- **用途**：照設計準則把版面、配色、間距、字級一次調到位，不用憑感覺試
- **安裝**：

```bash
npx skills add "nextlevelbuilder/ui-ux-pro-max-skill" --skill "ui-ux-pro-max" -g
```

### 19 不像模板的前端

- **Skill**：`design-taste-frontend`
- **來源**：社群 — [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill)（你的 Fork：[jokersosmart/taste-skill](https://github.com/jokersosmart/taste-skill)）
- **用途**：先判斷該走哪個設計方向，再做出不像套模板的介面；改版時會先做一次體檢
- **安裝**：

```bash
npx skills add "leonxlnx/taste-skill" --skill "design-taste-frontend" -g
```

### 20 高級感視覺

- **Skill**：`high-end-visual-design`
- **來源**：社群 — [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill)（你的 Fork：[jokersosmart/taste-skill](https://github.com/jokersosmart/taste-skill)）
- **用途**：把高階設計公司的字體、間距、陰影、卡片結構與動態寫成規則，擋掉廉價預設值
- **安裝**：

```bash
npx skills add "leonxlnx/taste-skill" --skill "high-end-visual-design" -g
```

### 21 海報與圖稿

- **Skill**：`canvas-design`
- **來源**：官方 — [anthropics/skills](https://github.com/anthropics/skills)（你的 Fork：[jokersosmart/skills-1](https://github.com/jokersosmart/skills-1)）
- **用途**：直接產出 png 或 pdf 的海報、社群圖、靜態平面稿
- **安裝**：

```bash
npx skills add "anthropics/skills" --skill "canvas-design" -g
```

### 22 品牌規範套用

- **Skill**：`brand-guidelines`
- **來源**：官方 — [anthropics/skills](https://github.com/anthropics/skills)（你的 Fork：[jokersosmart/skills-1](https://github.com/jokersosmart/skills-1)）
- **用途**：把一整套品牌色與字體規範套到簡報、文件、網頁，維持視覺一致
- **安裝**：

```bash
npx skills add "anthropics/skills" --skill "brand-guidelines" -g
```

### 23 一鍵換主題

- **Skill**：`theme-factory`
- **來源**：官方 — [anthropics/skills](https://github.com/anthropics/skills)（你的 Fork：[jokersosmart/skills-1](https://github.com/jokersosmart/skills-1)）
- **用途**：內建 10 套主題，一句話套到已做好的簡報、文件或網頁，也能當場生新主題
- **安裝**：

```bash
npx skills add "anthropics/skills" --skill "theme-factory" -g
```

## 04 進階 Skill（4 個）

讓 AI 自己長出新能力

### 24 互動網頁生成

- **Skill**：`web-artifacts-builder`
- **來源**：官方 — [anthropics/skills](https://github.com/anthropics/skills)（你的 Fork：[jokersosmart/skills-1](https://github.com/jokersosmart/skills-1)）
- **用途**：用 React、Tailwind、shadcn/ui 做出有狀態、可多頁切換的小應用
- **安裝**：

```bash
npx skills add "anthropics/skills" --skill "web-artifacts-builder" -g
```

### 25 Skill Creator

- **Skill**：`skill-creator`
- **來源**：官方 — [anthropics/skills](https://github.com/anthropics/skills)（你的 Fork：[jokersosmart/skills-1](https://github.com/jokersosmart/skills-1)）
- **用途**：把你自己的工作流程或專業知識打包成可重複使用的 Skill
- **安裝**：

```bash
npx skills add "anthropics/skills" --skill "skill-creator" -g
```

### 26 Find Skills

- **Skill**：`find-skills`
- **來源**：社群 — [vercel-labs/skills](https://github.com/vercel-labs/skills)（你的 Fork：[jokersosmart/skills-2](https://github.com/jokersosmart/skills-2)）
- **用途**：直接問 AI 幫你搜出符合需求的 Skill 與安裝方式
- **安裝**：

```bash
npx skills add "vercel-labs/skills" --skill "find-skills" -g
```

### 27 拷問我（Grill Me）

- **Skill**：`grilling`
- **來源**：社群 — [mattpocock/skills](https://github.com/mattpocock/skills)（你的 Fork：[jokersosmart/grill_me_skills](https://github.com/jokersosmart/grill_me_skills)）
- **用途**：把你的計畫丟給 AI 一路追問，挖出沒想到的風險與漏洞
- **安裝**：

```bash
npx skills add "mattpocock/skills" --skill "grilling" -g
```

## 05 GitHub 熱門 Skill 合集（3 個）

一次裝滿一整包

### 28 Anthropic 官方 Skill 合集

- **Skill**：`anthropics/skills（整包 17 個）`
- **來源**：官方 — [anthropics/skills](https://github.com/anthropics/skills)（你的 Fork：[jokersosmart/skills-1](https://github.com/jokersosmart/skills-1)）
- **用途**：官方維護的整包：PDF、Word、Excel、簡報、設計、網頁、造 Skill 一次補齊
- **安裝**：

```bash
npx skills add "anthropics/skills" -g
```

### 29 Superpowers

- **Skill**：`obra/superpowers（14 個流程 Skill）`
- **來源**：社群 — [obra/superpowers](https://github.com/obra/superpowers)（你的 Fork：[jokersosmart/superpowers](https://github.com/jokersosmart/superpowers)）
- **用途**：從腦力激盪、寫計畫、測試驅動開發、系統化除錯到程式碼審查的一整套工作方法
- **安裝**：

```bash
npx skills add "obra/superpowers" -g
```

### 30 Matt Pocock

- **Skill**：`mattpocock/skills（近 30 個）`
- **來源**：社群 — [mattpocock/skills](https://github.com/mattpocock/skills)（你的 Fork：[jokersosmart/grill_me_skills](https://github.com/jokersosmart/grill_me_skills)）
- **用途**：Total TypeScript 作者自用的工作環境：發想、拆規格、查資料、專案交接
- **安裝**：

```bash
npx skills add "mattpocock/skills" -g
```

## 一鍵整包（想一次裝滿）

```bash
# Anthropic 官方 Skill 合集（17 個）
npx skills add "anthropics/skills" -g

# Superpowers（14 個專案流程 Skill）
npx skills add "obra/superpowers" -g

# Matt Pocock（近 30 個）
npx skills add "mattpocock/skills" -g
```

## 已 Fork 的 11 個來源儲存庫

| 儲存庫 | 收錄條目 | 你的 Fork |
| --- | --- | --- |
| [anthropics/skills](https://github.com/anthropics/skills) | 01、02、03、04、06、16、21、22、23、24、25、28 | [jokersosmart/skills-1](https://github.com/jokersosmart/skills-1) |
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | 05 | [jokersosmart/obsidian-skills](https://github.com/jokersosmart/obsidian-skills) |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 07、27、30 | [jokersosmart/grill_me_skills](https://github.com/jokersosmart/grill_me_skills) |
| [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) | 08 | [jokersosmart/baoyu-skills](https://github.com/jokersosmart/baoyu-skills) |
| [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | 09 | [jokersosmart/agent-browser](https://github.com/jokersosmart/agent-browser) |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 10、11、12、13、14、15 | [jokersosmart/marketingskills](https://github.com/jokersosmart/marketingskills) |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | 17 | [jokersosmart/agent-skills-2](https://github.com/jokersosmart/agent-skills-2) |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 18 | [jokersosmart/ui-ux-pro-max-skill](https://github.com/jokersosmart/ui-ux-pro-max-skill) |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 19、20 | [jokersosmart/taste-skill](https://github.com/jokersosmart/taste-skill) |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | 26 | [jokersosmart/skills-2](https://github.com/jokersosmart/skills-2) |
| [obra/superpowers](https://github.com/obra/superpowers) | 29 | [jokersosmart/superpowers](https://github.com/jokersosmart/superpowers) |

---

來源：PressPlay《AI 外掛懶人包》2026 Q3 版（17 頁）。原始 PDF 未收錄在本儲存庫；本清單只整理 Skill 名稱、來源專案與安裝指令等事實資訊，用途說明為改寫摘要，非原文轉載。
