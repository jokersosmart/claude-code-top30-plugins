#!/usr/bin/env python3
"""Build data/pdf-lazy-pack-skills.csv and docs/ai-skill-lazy-pack-30.md.

Source: 《AI 外掛懶人包 · 30 個裝了就有感的 AI Skill》(PressPlay, 2026 Q3, 17 頁).
Only factual fields (skill name, repo, install command) are reproduced; the
one-line summaries are rewritten, not copied from the PDF.
"""
import csv
from pathlib import Path

G1 = "01 辦公室日常"
G2 = "02 行銷與文案"
G3 = "03 設計與視覺"
G4 = "04 進階 Skill"
G5 = "05 GitHub 熱門 Skill 合集"

A = "官方"
C = "社群"

# no, group, title, skill, source, repo, use_case, prompts(list)
S = [
    (1, G1, "PDF 全能救星", "pdf", A, "anthropics/skills",
     "合併、拆頁、轉向、填表單、加浮水印，掃描檔 OCR 成可搜尋文字，全程在本機處理",
     ['npx skills add "anthropics/skills" --skill "pdf" -g']),
    (2, G1, "Word / Excel 自動生成", "docx / xlsx", A, "anthropics/skills",
     "把會議記錄排成正式 Word 報告，或把訂單資料整理成帶公式與樞紐分析的 Excel",
     ['npx skills add "anthropics/skills" --skill "docx" -g',
      'npx skills add "anthropics/skills" --skill "xlsx" -g']),
    (3, G1, "PPT 自動生成", "pptx", A, "anthropics/skills",
     "丟大綱或一段文字，直接生出排版好的簡報檔",
     ['npx skills add "anthropics/skills" --skill "pptx" -g']),
    (4, G1, "文件共筆助手", "doc-coauthoring", A, "anthropics/skills",
     "寫提案、規格書、決策紀錄時，帶著你補齊背景、一輪一輪修稿，最後檢查讀者讀不讀得懂",
     ['npx skills add "anthropics/skills" --skill "doc-coauthoring" -g']),
    (5, G1, "Obsidian 筆記術", "obsidian-skills", C, "obsidianmd/obsidian-skills",
     "把雜亂想法整理成 Obsidian 筆記、Canvas 心智圖與 Bases 資料庫，也能把網頁清乾淨存成筆記",
     ['npx skills add "kepano/obsidian-skills" -g']),
    (6, G1, "內部溝通文件", "internal-comms", A, "anthropics/skills",
     "週報、專案進度、公司公告、FAQ、事故報告，照 3P（進度／計畫／問題）格式產出",
     ['npx skills add "anthropics/skills" --skill "internal-comms" -g']),
    (7, G1, "資料查證研究員", "research", C, "mattpocock/skills",
     "找第一手資料查證後整理成附出處的筆記檔，降低 AI 隨口編答案的風險",
     ['npx skills add "mattpocock/skills" --skill "research" -g']),
    (8, G1, "寶玉精翻", "baoyu-translate", C, "JimLiu/baoyu-skills",
     "快翻／一般／精翻三種模式，可帶自訂詞彙表讓專有名詞整篇統一",
     ['npx skills add "jimliu/baoyu-skills" --skill "baoyu-translate" -g']),
    (9, G1, "AI 代開瀏覽器", "agent-browser", C, "vercel-labs/agent-browser",
     "讓 AI 真的開瀏覽器開網頁、填表單、按按鈕、截圖、抓資料，也能操作桌面程式",
     ['npx skills add "vercel-labs/agent-browser" -g']),

    (10, G2, "SEO 健檢", "seo-audit", C, "coreyhaines31/marketingskills",
     "從標題描述、頁面速度、索引爬取錯誤到站內結構列出問題，並排出先修順序",
     ['npx skills add "coreyhaines31/marketingskills" --skill "seo-audit" -g']),
    (11, G2, "內容策略規劃", "content-strategy", C, "coreyhaines31/marketingskills",
     "決定該產出哪些內容、把題目歸成主題群、排編輯行事曆、定內容支柱",
     ['npx skills add "coreyhaines31/marketingskills" --skill "content-strategy" -g']),
    (12, G2, "網站文案", "copywriting", C, "coreyhaines31/marketingskills",
     "寫或改首頁、活動頁、定價頁的說服性文字：主標、副標、首屏、價值主張、CTA",
     ['npx skills add "coreyhaines31/marketingskills" --skill "copywriting" -g']),
    (13, G2, "廣告素材量產", "ad-creative", C, "coreyhaines31/marketingskills",
     "一次產出大量廣告標題與描述，支援 Google、Meta、LinkedIn 格式與素材測試規劃",
     ['npx skills add "coreyhaines31/marketingskills" --skill "ad-creative" -g']),
    (14, G2, "行銷心理學", "marketing-psychology", C, "coreyhaines31/marketingskills",
     "把定錨、社會認同、稀缺、損失趨避、框架效應套進行銷與文案檢視",
     ['npx skills add "coreyhaines31/marketingskills" --skill "marketing-psychology" -g']),
    (15, G2, "名單誘餌設計", "lead-magnets", C, "coreyhaines31/marketingskills",
     "設計換得到 email 名單的免費資源：送什麼、怎麼包裝、到達頁怎麼寫",
     ['npx skills add "coreyhaines31/marketingskills" --skill "lead-magnets" -g']),

    (16, G3, "網頁前端設計", "frontend-design", A, "anthropics/skills",
     "不寫前端也能做出排版與互動到位、有質感的頁面或後台介面",
     ['npx skills add "anthropics/skills" --skill "frontend-design" -g']),
    (17, G3, "網頁介面體檢", "web-design-guidelines", C, "vercel-labs/agent-skills",
     "用 Vercel 的網頁介面準則逐項審查你的頁面，包含無障礙與使用體驗",
     ['npx skills add "vercel-labs/agent-skills" --skill "web-design-guidelines" -g']),
    (18, G3, "UI/UX Pro MAX", "ui-ux-pro-max", C, "nextlevelbuilder/ui-ux-pro-max-skill",
     "照設計準則把版面、配色、間距、字級一次調到位，不用憑感覺試",
     ['npx skills add "nextlevelbuilder/ui-ux-pro-max-skill" --skill "ui-ux-pro-max" -g']),
    (19, G3, "不像模板的前端", "design-taste-frontend", C, "Leonxlnx/taste-skill",
     "先判斷該走哪個設計方向，再做出不像套模板的介面；改版時會先做一次體檢",
     ['npx skills add "leonxlnx/taste-skill" --skill "design-taste-frontend" -g']),
    (20, G3, "高級感視覺", "high-end-visual-design", C, "Leonxlnx/taste-skill",
     "把高階設計公司的字體、間距、陰影、卡片結構與動態寫成規則，擋掉廉價預設值",
     ['npx skills add "leonxlnx/taste-skill" --skill "high-end-visual-design" -g']),
    (21, G3, "海報與圖稿", "canvas-design", A, "anthropics/skills",
     "直接產出 png 或 pdf 的海報、社群圖、靜態平面稿",
     ['npx skills add "anthropics/skills" --skill "canvas-design" -g']),
    (22, G3, "品牌規範套用", "brand-guidelines", A, "anthropics/skills",
     "把一整套品牌色與字體規範套到簡報、文件、網頁，維持視覺一致",
     ['npx skills add "anthropics/skills" --skill "brand-guidelines" -g']),
    (23, G3, "一鍵換主題", "theme-factory", A, "anthropics/skills",
     "內建 10 套主題，一句話套到已做好的簡報、文件或網頁，也能當場生新主題",
     ['npx skills add "anthropics/skills" --skill "theme-factory" -g']),

    (24, G4, "互動網頁生成", "web-artifacts-builder", A, "anthropics/skills",
     "用 React、Tailwind、shadcn/ui 做出有狀態、可多頁切換的小應用",
     ['npx skills add "anthropics/skills" --skill "web-artifacts-builder" -g']),
    (25, G4, "Skill Creator", "skill-creator", A, "anthropics/skills",
     "把你自己的工作流程或專業知識打包成可重複使用的 Skill",
     ['npx skills add "anthropics/skills" --skill "skill-creator" -g']),
    (26, G4, "Find Skills", "find-skills", C, "vercel-labs/skills",
     "直接問 AI 幫你搜出符合需求的 Skill 與安裝方式",
     ['npx skills add "vercel-labs/skills" --skill "find-skills" -g']),
    (27, G4, "拷問我（Grill Me）", "grilling", C, "mattpocock/skills",
     "把你的計畫丟給 AI 一路追問，挖出沒想到的風險與漏洞",
     ['npx skills add "mattpocock/skills" --skill "grilling" -g']),

    (28, G5, "Anthropic 官方 Skill 合集", "anthropics/skills（整包 17 個）", A, "anthropics/skills",
     "官方維護的整包：PDF、Word、Excel、簡報、設計、網頁、造 Skill 一次補齊",
     ['npx skills add "anthropics/skills" -g']),
    (29, G5, "Superpowers", "obra/superpowers（14 個流程 Skill）", C, "obra/superpowers",
     "從腦力激盪、寫計畫、測試驅動開發、系統化除錯到程式碼審查的一整套工作方法",
     ['npx skills add "obra/superpowers" -g']),
    (30, G5, "Matt Pocock", "mattpocock/skills（近 30 個）", C, "mattpocock/skills",
     "Total TypeScript 作者自用的工作環境：發想、拆規格、查資料、專案交接",
     ['npx skills add "mattpocock/skills" -g']),
]

GROUPS = [G1, G2, G3, G4, G5]
GROUP_DESC = {
    G1: "把最花時間的例行工作交給 AI：文件、簡報、筆記、查證、瀏覽器操作",
    G2: "從想題目、寫文案到投廣告，一路交給 AI",
    G3: "讓 AI 做出來的東西不再一看就廉價",
    G4: "讓 AI 自己長出新能力",
    G5: "一次裝滿一整包",
}

root = Path(__file__).parent
fork_map = {}
with open(root / "data/pdf-lazy-pack-repos.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        fork_map[r["upstream_repo"].lower()] = r["fork_repo"]

rows = []
for no, g, title, skill, src, repo, use, prompts in S:
    rows.append({
        "no": f"{no:02d}",
        "group": g,
        "title": title,
        "skill": skill,
        "source": src,
        "repo": repo,
        "fork": fork_map.get(repo.lower(), ""),
        "use_case": use,
        "install_prompt": "\n".join(f"請幫我安裝這個 Skill，執行：{p}" for p in prompts),
        "install_command": "\n".join(prompts),
    })

with open(root / "data/pdf-lazy-pack-skills.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

# ---------- Markdown ----------
L = []
L += ["# AI 外掛懶人包：30 個 Skill 安裝清單", "",
      "把 PressPlay《AI 外掛懶人包 · 30 個裝了就有感的 AI Skill》（2026 Q3）的 30 個條目整理成可勾選的清單。"
      "每一條都有 Skill 名稱、用途、來源與可直接複製的安裝指令；30 條其實只出自 11 個 GitHub 儲存庫，"
      "全部已 Fork 到 [@jokersosmart](https://github.com/jokersosmart)，對照見 [`data/pdf-lazy-pack-repos.csv`](../data/pdf-lazy-pack-repos.csv)。", "",
      "> 安裝指令為 `npx skills add <repo> --skill \"<skill>\" -g`，需要 Claude Code、Cursor 這類 AI agent 才能用；"
      "標「社群」的由第三方維護，裝上後會以你 AI 工具的完整權限執行，建議先看過內容再裝。", "",
      "## 怎麼用這份清單", "",
      "1. 想一次補齊常用能力：直接跳到[第 5 群](#05-github-熱門-skill-合集3-個)，把三個整包指令貼給 AI。",
      "2. 只缺某一塊：在對應群組找到那一條，複製「安裝指令」或「安裝 prompt」。",
      "3. 裝完想確認：請 AI 列出已載入的 skill，或看各專案 README 的驗證方式。", "",
      "## 一眼看全 30 個", "",
      "| # | 名稱 | Skill | 來源 | 用途 |",
      "| --- | --- | --- | --- | --- |"]
for no, g, title, skill, src, repo, use, prompts in S:
    L.append(f"| {no:02d} | {title} | `{skill}` | {src} | {use} |")
L.append("")

for g in GROUPS:
    items = [s for s in S if s[1] == g]
    L += [f"## {g}（{len(items)} 個）", "", GROUP_DESC[g], ""]
    for no, _, title, skill, src, repo, use, prompts in items:
        fork = fork_map.get(repo.lower(), "")
        L.append(f"### {no:02d} {title}")
        L.append("")
        L.append(f"- **Skill**：`{skill}`")
        L.append(f"- **來源**：{src} — [{repo}](https://github.com/{repo})"
                 + (f"（你的 Fork：[{fork}](https://github.com/{fork})）" if fork else ""))
        L.append(f"- **用途**：{use}")
        L.append("- **安裝**：")
        L.append("")
        L.append("```bash")
        L += prompts
        L.append("```")
        L.append("")

L += ["## 一鍵整包（想一次裝滿）", "",
      "```bash",
      '# Anthropic 官方 Skill 合集（17 個）',
      'npx skills add "anthropics/skills" -g',
      '',
      '# Superpowers（14 個專案流程 Skill）',
      'npx skills add "obra/superpowers" -g',
      '',
      '# Matt Pocock（近 30 個）',
      'npx skills add "mattpocock/skills" -g',
      "```", "",
      "## 已 Fork 的 11 個來源儲存庫", "",
      "| 儲存庫 | 收錄條目 | 你的 Fork |", "| --- | --- | --- |"]
per_repo = {}
for no, g, title, skill, src, repo, use, prompts in S:
    per_repo.setdefault(repo, []).append(f"{no:02d}")
for repo, nos in per_repo.items():
    fork = fork_map.get(repo.lower(), "")
    L.append(f"| [{repo}](https://github.com/{repo}) | {'、'.join(nos)} | "
             + (f"[{fork}](https://github.com/{fork}) |" if fork else "— |"))
L += ["", "---", "",
      "來源：PressPlay《AI 外掛懶人包》2026 Q3 版（17 頁）。原始 PDF 未收錄在本儲存庫；"
      "本清單只整理 Skill 名稱、來源專案與安裝指令等事實資訊，用途說明為改寫摘要，非原文轉載。", ""]

out = root / "docs" / "ai-skill-lazy-pack-30.md"
out.parent.mkdir(exist_ok=True)
out.write_text("\n".join(L), encoding="utf-8")
print("wrote", len(rows), "skills ->", out)
