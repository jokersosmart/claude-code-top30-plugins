# GitHub 上爆紅的四個 AI Agent 工具（Reel 內容整理）

@aistart_up（AI平凡人創業學院）在 Instagram 發布的短影音，4 個工具都用一段話講清楚用途，留言「工具箱」可索取教學。這份整理把 4 個工具對回 GitHub 專案，附安裝方式與 Fork 位址。

| 項目 | 內容 |
| --- | --- |
| 原始貼文 | [instagram.com/reel/DeMEIRIBTiW](https://www.instagram.com/reel/DeMEIRIBTiW/) |
| 帳號 | [@aistart_up](https://www.instagram.com/aistart_up/)（AI平凡人創業學院）、合拍 [@brec911](https://www.instagram.com/brec911/) |
| 發布時間 | 2026-10-07 |
| 互動 | 6.9K 讚、5.1K 則留言（幾乎全是「工具箱」） |
| 配樂 | Denis Podberezny • Minimal Tech |
| 整理時間 | 2026-12-02 |

## 說明文字（原文）

> (⁠.⁠ ⁠❛⁠ ⁠ᴗ⁠ ⁠❛⁠.⁠)GitHub 上爆紅的四個 AI agent 工具！
> 讓開發效率直接起飛的熱門 AI 工具，一次整理給你。
>
> ① Graft
> 把你的程式碼專案（像是你寫的 AI 自動化腳本）整理成一張地圖，一眼看懂整個結構。
> Claude Code 要改程式時，馬上就找得到該改哪裡，官方說最多便宜 4 倍、快 3 倍。
>
> ② Agency Agents
> 內建 18 個部門、超過 230 位 AI 員工。
> 要做什麼工作，直接挑一位適合的派下去就好。
>
> ③ Codebase Memory MCP
> 幫你的 AI 助理記住整個專案的程式碼結構。
> 改程式之前，先查出會牽動到哪些地方，比較不會改了這裡、壞了那裡。
>
> ④ OpenMontage
> 等於一整個影片製作團隊。
> 丟一個主題進去，腳本、圖片、字幕到剪輯都會幫你做，你只要在幾個關卡按核准就好。
>
> 留言「工具箱」，我把詳細教學傳給你！

## 四個工具對照

| # | 影片名稱 | 對應 GitHub 專案 | 星數（2026-12-02） | 你的 Fork |
| --- | --- | --- | --- | --- |
| ① | Graft | [trailhq/Trail-Code](https://github.com/trailhq/Trail-Code)（Graft 已改名） | 11,573 | [jokersosmart/Trail-Code](https://github.com/jokersosmart/Trail-Code) |
| ② | Agency Agents | [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) | 172,639 | [jokersosmart/agency-agents](https://github.com/jokersosmart/agency-agents) |
| ③ | Codebase Memory MCP | [DeusData/codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) | 49,484 | [jokersosmart/codebase-memory-mcp](https://github.com/jokersosmart/codebase-memory-mcp) |
| ④ | OpenMontage | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 84,929 | [jokersosmart/OpenMontage](https://github.com/jokersosmart/OpenMontage) |

---

## ① Graft → 現名 Trail-Code

**影片說法**：把程式碼專案整理成一張地圖，Claude Code 改程式時馬上找得到該改哪裡；官方稱最多省 4 倍 token、快 3 倍。

**專案現況**：`trailhq/Graft` 已重新導向 `trailhq/Trail-Code`，README 明確寫「Graft is now Trail-code」，graft 成為其中的「code map」功能，另外加上團隊決策的 learnings。README 公布的實測是 46% 更少工具呼叫、60% 更少時間、42% 更少未快取 input token（162 次執行），SWE-bench Verified 從 27/50 進步到 33/50。

```bash
npm install -g @trailhq/trail-code && trail init
```

## ② Agency Agents

**影片說法**：18 個部門、超過 230 位 AI 員工，挑一位派下去就好。

**專案現況**：`msitarzewski/agency-agents` 是一整套角色庫，涵蓋工程、設計、行銷、財務等部門，可安裝進 Claude Code、Cursor、Codex、Gemini CLI、OpenCode 等十幾種工具；另有桌面版 App（`brew install --cask msitarzewski/agency-agents/agency-agents`）瀏覽與一鍵安裝。

```bash
git clone https://github.com/msitarzewski/agency-agents.git
cd agency-agents && ./scripts/install.sh --tool claude-code   # 只裝需要的部門可改參數
```

## ③ Codebase Memory MCP

**影片說法**：幫 AI 助理記住整個專案的程式碼結構，改程式前先查會牽動到哪裡。

**專案現況**：`DeusData/codebase-memory-mcp` 在本機建索引，提供 MCP 介面的符號、全文與語意搜尋，能追呼叫者、依賴、Docker／K8s／Terraform 等基礎設施關係；附 CBM Lens 可視化介面（資料夾變平台、檔案變區塊）。索引與查詢全在本機，不需託管服務或 API key。

```bash
curl -fsSL https://raw.githubusercontent.com/DeusData/codebase-memory-mcp/main/install.sh | bash
```

## ④ OpenMontage

**影片說法**：等於一整個影片製作團隊，丟一個主題進去，腳本、圖片、字幕到剪輯都幫你做，只要在幾個關卡按核准。

**專案現況**：開源的 agentic 影片製作系統，主打多條製作流程與大量工具、技能檔，讓 AI 助手變成影片工作室；這也是 Instagram 那篇「30 個外掛」清單裡第 5 層的其中一個。

```bash
git clone https://github.com/OpenMontageInc/OpenMontage.git
cd OpenMontage && make setup
```

---

## 備註

- 星數為 2026-12-02 查詢的即時數字，與影片發布時的數字不同。
- 「Graft」在影片裡是舊名稱，搜尋時打 `graft` 會找到一堆同名專案（Go 的 struct mapper、Raft 實作、SOCKS5 代理等），正確的是 `trailhq/Trail-Code`。
- 留言區 5.1K 則幾乎全是「工具箱」或「工具箱🧰」，屬關鍵字觸發私訊的引流設計；影片本身沒有公開 GitHub 連結，上表的專案是依描述逐一比對出來的。
- 四個專案全部已 Fork 到 [@jokersosmart](https://github.com/jokersosmart)；其中 `agency-agents` 是 2026-07-03 就已存在的 Fork。
