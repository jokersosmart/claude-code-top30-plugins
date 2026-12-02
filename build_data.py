#!/usr/bin/env python3
"""Build data/plugins.csv and data/plugins.json from the extracted post content."""
import csv, json, subprocess

P = [
    # layer_no, layer, name, stars_text, stars_num, one_liner, target, commands, repo
    (1, "像資深工程師一樣寫程式", "Superpowers", "32.8 萬", 328000, "先規劃、會測試、會自己檢查", "Claude Code",
     ["/plugin install superpowers@claude-plugins-official"], "obra/superpowers"),
    (1, "像資深工程師一樣寫程式", "Matt Pocock Skills", "33.4 萬", 334000, "先拷問你的計畫，再邊寫邊測", "終端機",
     ["npx skills@latest add mattpocock/skills"], "mattpocock/skills"),
    (1, "像資深工程師一樣寫程式", "ECC", "31.2 萬", 312000, "技能、記憶、安全，一次裝好", "終端機",
     ["npx ecc-universal@2.2.3 setup"], "affaan-m/ECC"),
    (1, "像資深工程師一樣寫程式", "Karpathy Skills", "23.6 萬", 236000, "一份 CLAUDE.md，讓程式寫得更好", "Claude Code",
     ["/plugin marketplace add multica-ai/andrej-karpathy-skills",
      "/plugin install andrej-karpathy-skills@karpathy-skills"], "multica-ai/andrej-karpathy-skills"),
    (1, "像資深工程師一樣寫程式", "Ponytail", "20 萬", 200000, "程式越少越好，最簡單的修法贏", "Claude Code",
     ["/plugin marketplace add DietrichGebert/ponytail",
      "/plugin install ponytail@ponytail"], "DietrichGebert/ponytail"),
    (1, "像資深工程師一樣寫程式", "Agent Skills", "12.1 萬", 121000, "資深工程師的習慣，一步一步來", "Claude Code",
     ["/plugin marketplace add addyosmani/agent-skills",
      "/plugin install agent-skills@addy-agent-skills"], "addyosmani/agent-skills"),

    (2, "研究和理解", "REA", "48.1 萬", 481000, "拆給你看任何 App 實際上怎麼運作", "終端機",
     ["npx rea-agents setup"], "morluto/rea"),
    (2, "研究和理解", "Graphify", "15.4 萬", 154000, "把文件和程式變成一張地圖", "終端機",
     ["uv tool install graphifyy", "graphify install"], "Graphify-Labs/graphify"),
    (2, "研究和理解", "Agent Reach", "11.5 萬", 115000, "免費讀 X、Reddit、YouTube", "Claude Code",
     ["Install Agent Reach: https://raw.githubusercontent.com/Panniantong/Agent-Reach/main/docs/install.md"],
     "Panniantong/Agent-Reach"),
    (2, "研究和理解", "Understand Anything", "9.5 萬", 95000, "用圖解釋任何一套程式碼", "Claude Code",
     ["/plugin marketplace add Egonex-AI/Understand-Anything",
      "/plugin install understand-anything"], "Egonex-AI/Understand-Anything"),
    (2, "研究和理解", "Career Ops", "8.5 萬", 85000, "拿你的履歷幫職缺打分數", "終端機",
     ["npx @santifer/career-ops init"], "career-ops-hq/career-ops"),
    (2, "研究和理解", "Last 30 Days", "7.6 萬", 76000, "幫你查 Reddit、X、YouTube 等平台", "Claude Code",
     ["/plugin marketplace add mvanhorn/last30days-skill",
      "/plugin install last30days"], "mvanhorn/last30days-skill"),

    (3, "大專案、省額度", "gstack", "14.3 萬", 143000, "一個 CEO、設計師加品管團隊", "終端機",
     ["git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git ~/.claude/skills/gstack",
      "cd ~/.claude/skills/gstack && ./setup"], "garrytan/gstack"),
    (3, "大專案、省額度", "Caveman", "12.3 萬", 123000, "回答更短，用量更少", "Claude Code",
     ["/plugin marketplace add JuliusBrussee/caveman",
      "/plugin install caveman@caveman"], "JuliusBrussee/caveman"),
    (3, "大專案、省額度", "Claude-Mem", "12 萬", 120000, "記得之前的對話", "終端機",
     ["npx claude-mem install"], "thedotmack/claude-mem"),
    (3, "大專案、省額度", "Headroom", "8.1 萬", 81000, "Claude 讀檔之前先把檔案壓小", "終端機",
     ["uv tool install --python 3.13 \"headroom-ai[all]\""], "headroomlabs-ai/headroom"),
    (3, "大專案、省額度", "GSD", "6.4 萬", 64000, "規劃大型專案，做到後面不會跑掉", "終端機",
     ["npx @opengsd/gsd-core@latest"], ""),
    (3, "大專案、省額度", "BMAD Method", "5.6 萬", 56000, "一整組敏捷開發的 AI 團隊", "終端機",
     ["npx bmad-method install"], "bmad-code-org/BMAD-METHOD"),

    (4, "設計和視覺", "UI UX Pro Max", "15.5 萬", 155000, "用設計師的眼光做 App 和網站", "Claude Code",
     ["/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill",
      "/plugin install ui-ux-pro-max@ui-ux-pro-max-skill"], "nextlevelbuilder/ui-ux-pro-max-skill"),
    (4, "設計和視覺", "Taste", "12.2 萬", 122000, "給 Claude 美術方向", "Claude Code",
     ["/plugin marketplace add Leonxlnx/taste-skill",
      "/plugin install taste-skill@taste-skill"], "Leonxlnx/taste-skill"),
    (4, "設計和視覺", "Archify", "10.1 萬", 101000, "把任何想法變成一張圖", "終端機",
     ["npx skills add tt-ai/archify -g"], "tt-a1i/archify"),
    (4, "設計和視覺", "Impeccable", "11.8 萬", 118000, "給 Claude 一套設計語言", "終端機",
     ["npx impeccable install"], "pbakaus/impeccable"),
    (4, "設計和視覺", "PPT Master", "8.1 萬", 81000, "真的能編輯的 PowerPoint 簡報", "終端機",
     ["git clone https://github.com/hugohe3/ppt-master.git",
      "cd ppt-master && pip install -r requirements.txt"], "hugohe3/ppt-master"),
    (4, "設計和視覺", "Diagram Design", "7.4 萬", 74000, "乾淨、像雜誌的圖表", "Claude Code",
     ["/plugin marketplace add cathrynlavery/diagram-design",
      "/plugin install diagram-design@diagram-design"], "cathrynlavery/diagram-design"),

    (5, "寫作和影片", "Skills (Anthropic)", "20.2 萬", 202000, "Word、Excel、PowerPoint 和 PDF", "Claude Code",
     ["/plugin marketplace add anthropics/skills",
      "/plugin install document-skills@anthropic-agent-skills"], "anthropics/skills"),
    (5, "寫作和影片", "OpenMontage", "8.4 萬", 84000, "一整間 AI 影片工作室", "終端機",
     ["git clone https://github.com/calesthio/OpenMontage.git",
      "cd OpenMontage && make setup"], "OpenMontageInc/OpenMontage"),
    (5, "寫作和影片", "HyperFrames", "9.1 萬", 91000, "把 HTML 變成影片", "終端機",
     ["npx skills add heygen-com/hyperframes"], "heygen-com/hyperframes"),
    (5, "寫作和影片", "Humanizer", "7.4 萬", 74000, "把文字裡的 AI 痕跡拿掉", "Claude Code",
     ["/plugin marketplace add blader/humanizer",
      "/plugin install humanizer@humanizer"], "blader/humanizer"),
    (5, "寫作和影片", "I Have ADHD", "6.3 萬", 63000, "答案先講", "Claude Code",
     ["/plugin marketplace add ayghri/i-have-adhd",
      "/plugin install i-have-adhd@i-have-adhd"], "ayghri/i-have-adhd"),
    (5, "寫作和影片", "Marketing Skills", "6.3 萬", 63000, "文案、SEO、轉換率優化", "Claude Code",
     ["/plugin marketplace add coreyhaines31/marketingskills",
      "/plugin install marketing-skills@marketingskills"], "coreyhaines31/marketingskills"),
]

STARTERS = {1: "Superpowers", 2: "Last 30 Days", 3: "Caveman", 4: "UI UX Pro Max", 5: "Skills (Anthropic)"}


def live_stars(repo):
    if not repo:
        return ""
    try:
        out = subprocess.run(
            ["gh", "api", f"repos/{repo}", "--jq", ".stargazers_count"],
            capture_output=True, text=True, timeout=30)
        return out.stdout.strip() if out.returncode == 0 else ""
    except Exception:
        return ""


rows = []
for i, (layer_no, layer, name, stars_text, stars_num, one_liner, target, cmds, repo) in enumerate(P, 1):
    rows.append({
        "id": i,
        "layer_no": layer_no,
        "layer": layer,
        "name": name,
        "stars_in_post": stars_text,
        "stars_in_post_num": stars_num,
        "one_liner": one_liner,
        "install_target": target,
        "install_commands": "\n".join(cmds),
        "recommended_for_layer": "yes" if STARTERS.get(layer_no) == name else "",
        "github_repo": repo,
        "github_url": f"https://github.com/{repo}" if repo else "",
        "stars_current": live_stars(repo),
        "stars_checked_at": "2026-12-02" if repo else "",
    })

with open("data/plugins.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

with open("data/plugins.json", "w", encoding="utf-8") as f:
    json.dump({
        "source": "https://www.instagram.com/p/DgZMVAeHQEC/",
        "author": "@jasonxtsai",
        "posted": "2026-11-30",
        "stars_basis": "2026-11-28",
        "collected_at": "2026-12-02",
        "total": len(rows),
        "plugins": rows,
    }, f, ensure_ascii=False, indent=2)

print("wrote", len(rows), "plugins")
