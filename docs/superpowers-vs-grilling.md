# Superpowers 與 Grilling 拆解：流程護欄，對上一棵決策樹

寫給自己看的版本。讀完的目標有兩個：看懂這兩包的設計邏輯，以及知道哪一個該在什麼時候開。

先講結論。

- **Superpowers** 把資深工程師的檢查點，寫成模型不能跳過的閘門。它管的是「一個功能從想法到合併」的整條路。
- **Grilling** 把需求澄清寫成一棵決策樹，一次只走一個節點。它管的是「動手前那一段」。
- 兩包在解同一個問題：好工程師的隱性習慣（先問清楚、先寫測試、跑過才說完成）平常只存在人腦裡，換一個模型就沒了。它們把這些習慣寫成每次都會被讀到的文字。

資料來源：`jokersosmart/superpowers`（上游 obra/superpowers，v6.0.2）與 `jokersosmart/grill_me_skills`（上游 mattpocock/skills，v1.2.0），2026-12-02 以 `git clone --depth 1` 取得。文中引用都附檔案路徑，可以自己開來看。

---

## 一、核心：各自在擋什麼

### Superpowers

專案 README 第一句就講清楚了：一套完整的軟體開發方法論，建立在可組合的技能之上，再加一些開場指令，確保模型真的會用到這些技能。

沒有它會怎樣：你把需求丟給模型，它直接開始寫程式。寫到一半發現理解錯，重來。改完說「完成了」，你問測試跑過沒，沒有。這是預設行為，不是模型特別懶。

它的解法是把流程切成一串有名字的階段，每個階段有一個技能檔，每個階段有進入下一階段的判準。14 個技能覆蓋：腦力激盪、寫計畫、隔離工作區、TDD、除錯、平行分派 subagent、送出與接收 code review、完成前驗證、收尾分支。另外還有一個 `writing-skills`，教你怎麼寫新的技能，屬於後設層。

### Grilling

它的核心是一句話：沿著決策樹，一次只走一個節點，直到你和模型對「要做什麼」有同一份理解。

沒有它會怎樣：模型要嘛一次丟十個問題給你，你只能給表面答案；要嘛自己假設需求，然後寫出一個不是你要的東西。

`grilling` 這個技能本身非常薄，行為都寫在 `docs/productivity/grilling.md` 裡。三個關鍵動作：

1. **一次一題**，等你回答才問下一題。理由是決策樹有依賴關係，後面的問題長什麼樣，取決於前面怎麼答。
2. **每題附上模型自己的建議答案**。你的工作從「想答案」變成「確認或推翻」，認知負荷低很多。
3. **程式碼查得到的不問你**。能用讀檔解決的疑問，模型自己去查。

還有一條：沒達成共識前不動手。這條和 Superpowers 的 HARD-GATE 是同一種思路，只是用在不同的位置。

---

## 二、憑什麼有效：它們各自在對抗哪種壞習慣

模型的行為由讀到的文字決定。這兩包的做法，是把「人類資深工程師會有的自我要求」轉寫成模型讀得進去、而且不敢跳過的指令。下表是對照。

| 模型常見的壞習慣 | 對應機制 | 出處與實際寫法 |
| --- | --- | --- |
| 急著動手，跳過設計 | `brainstorming` 的硬性閘門 | `skills/brainstorming/SKILL.md` 裡寫死：設計沒給你看過並核准前，不准呼叫任何實作技能、不准寫一行程式 |
| 說「完成了」但沒驗證 | `verification-before-completion` | 原句：沒有驗證就宣稱完成是說謊，不是效率。宣稱之前先跑指令、先看輸出 |
| 不知道有這套技能存在 | SessionStart 掛鉤注入開場說明 | `hooks/hooks.json` 在每次開場、清除、壓縮時注入 `using-superpowers` 的全文 |
| 覺得「這個太簡單不用走流程」 | 1% 規則 | 開場說明裡寫：只要有 1% 的可能用到某個技能，就必須呼叫，沒有商量餘地 |
| 一次丟十個問題 | 一次一題 | `grilling` 的單題節奏，後一題依前一題的答案生成 |
| 問你自己查得到的東西 | 能查就查 | 程式碼能回答的問題，模型自己去讀，不佔用你的注意力 |
| 範圍一直膨脹 | 刻意不做清單 | `.out-of-scope/` 三個檔案，記錄「這個專案不做什麼」與理由 |

最後一項特別值得學。`.out-of-scope/question-limits.md` 明講：不設提問數量上限。理由是有的計畫三題就夠，有的要五十題，設上限只會讓難題被草草收尾。想停就用人話喊停。把「不做什麼、為什麼不做」寫成檔案，比寫「要做什麼」更能看出維護者的判斷力。

---

## 三、怎麼做到的：檔案級拆解

### Superpowers 的三層結構

**第一層，manifest。** `.claude-plugin/plugin.json` 只放名字、版本、作者、授權、關鍵字。這層讓它成為一個可安裝的 plugin。旁邊的 `marketplace.json` 讓這個 repo 自己就是一個 marketplace，一行指令就能裝。

**第二層，掛鉤。** 這是整套機制的心臟。`hooks/hooks.json` 註冊一個 SessionStart 掛鉤，比對 `startup|clear|compact` 三種事件，呼叫 `hooks/run-hook.cmd session-start`。腳本做的事很簡單：讀出 `skills/using-superpowers/SKILL.md` 全文，轉成 JSON，塞進模型的開場 context。

腳本裡有兩個細節值得一提：

- 它會判斷宿主平台。Cursor 吃 `additional_context`，Claude Code 吃 `hookSpecificOutput.additionalContext`，其他平台吃頂層 `additionalContext`，而且註解寫明不能同時輸出，否則內容會重複。
- 它用 `printf` 而不是 heredoc，因為 bash 5.3 之後 heredoc 會卡住，issue 編號都寫在註解裡。

這兩點透露一件事：作者是真的在各種平台上踩過坑，才把這些寫進腳本。這種「連邊角情況都寫成註解」的習慣，比程式碼本身更值得學。

**第三層，技能。** 每個技能是一個資料夾，裡面一個 `SKILL.md`，開頭是 YAML frontmatter，只有 `name` 和 `description` 兩個必要欄位。`description` 決定模型什麼時候該用它，所以寫法都是「什麼情況該用」，例如 `verification-before-completion` 的 description 直接寫「當你準備宣稱完成、修好、通過測試，或準備 commit、開 PR 之前」。

**多平台移植。** 根目錄有一排對應目錄：`.claude-plugin`、`.codex-plugin`、`.cursor-plugin`、`.kimi-plugin`、`.opencode`、`.pi`，外加 `gemini-extension.json`。還有一份 `docs/porting-to-a-new-harness.md`，把「怎麼接到新平台」寫成流程。這是把移植成本降到最低的做法。

### Grilling 的三層結構

**第一層，原語。** `grilling` 本身不做別的，只做訪談。`grill-me` 的 SKILL.md 只有六行，正文一句「執行一次 /grilling 工作階段」，並且標記 `disable-model-invocation: true`，意思是只能由你手動叫，模型不會自己觸發。真正的內容都在 `grilling` 裡。

**第二層，入口。** `grill-me` 只訪談；`grill-with-docs` 訪談時順便產出 ADR 與詞彙表。兩個入口共用同一個原語，行為不會漂移。

**第三層，分桶與發佈控制。** `skills/` 底下分六個桶：engineering（17 個）、productivity（5 個）、in-progress（9 個）、deprecated（4 個）、misc（4 個）、personal（2 個）。只有前兩個桶會發佈，`plugin.json` 用陣列把 22 個技能逐一路徑列出，其餘的完全不曝光。

這種「分桶加白名單」的做法，好處是草稿、退役、私人技能可以跟正式技能放在同一個 repo，卻不會被裝進使用者環境。你不用另開一個 repo 藏東西。

### 兩邊都有的東西：把判斷留下來

- Superpowers 有 `RELEASE-NOTES.md`、`scripts/bump-version.sh`、`.version-bump.json`，版本管理自動化。
- Grilling 有 `.agents/adr/`（架構決策紀錄）、`.changeset/`（版本變更紀錄）、`.out-of-scope/`（刻意不做清單）。

`adr/0002-ship-as-a-claude-code-plugin.md` 就是一個很好的例子。它記錄了為什麼先只出 Claude Code 的 plugin、Codex 版往後延：Claude Code 的 `plugin.json` 可以接受技能路徑陣列，Codex 只接受單一路徑字串，而這個 repo 的技能分在兩個桶，單一路徑沒辦法只發佈其中兩桶。文中還寫了兩個被測試後否決的替代方案，連「符號連結在安裝時會被丟掉」這種細節都有。

決策背後的取捨寫到這個程度，半年後回頭看還知道當初為什麼這樣選。

---

## 四、怎麼串：長鏈對上短鏈

![Superpowers 的流程鏈](superpowers-chain.png)

Superpowers 的串法是長鏈，每一步都有產出物，也有進入下一步的條件。

1. 開場掛鉤先把 `using-superpowers` 塞進 context，模型從第一句話就知道有這套東西。
2. `brainstorming` 一次問一個問題，先看專案現況，再提兩到三個方案連同取捨，最後分段給你核准。核准後把設計寫成 `docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md` 並 commit。
3. `writing-plans` 把設計翻成計畫，標準是「一個沒品味、沒判斷力、怕測試的熱血新人也能照著做」。
4. 有 subagent 就走 `subagent-driven-development`，一個任務一個 subagent，做完檢查再往下；沒有就走 `executing-plans`，在當前 session 逐步執行。
5. 實作階段強制走 TDD，紅燈、綠燈、重構。
6. 卡住才進 `systematic-debugging`，寫程式前先進 `using-git-worktrees` 隔離工作區。
7. 最後 `requesting-code-review`、`receiving-code-review`、`verification-before-completion`、`finishing-a-development-branch` 收尾。

這條鏈的重點在於「不能跳」。每一步的輸出是下一步的輸入，模型想偷懶直接寫程式，會被閘門擋下來。

![Grilling 的決策樹與複用關係](grilling-tree.png)

Grilling 的串法是短鏈，加上被別人複用。

`grilling` 是原語，`grill-me` 與 `grill-with-docs` 是兩個前門，`triage`、`improve-codebase-architecture` 也直接叫它。文件裡講得很明白：把訪談技巧抽出來當唯一來源，其他需要訪談的技能就來呼叫，不用各自重寫一套。

這個設計讓「訪談」變成可組合的零件。你要純訪談，走 `grill-me`；要訪談加文件，走 `grill-with-docs`；要審程式碼架構，走 `improve-codebase-architecture`，它會自己叫訪談來釐清你的意圖。

還有一個小設計：`ask-matt` 是路由器。你記不住 22 個技能哪個該用，就問它。它用「flow（技能的路徑）」和「on-ramp（匯入主流程的入口）」這組詞來描述整個技能地圖。用一句話把系統講清楚，這本身就是一種能力。

---

## 五、八軸對照

| 軸 | Superpowers | Grilling |
| --- | --- | --- |
| 核心隱喻 | 工廠流水線，一道一道閘門 | 面試官，沿決策樹逐節點追問 |
| 怎麼保證被執行 | 開場掛鉤注入、硬性閘門、檢查清單 | 單題節奏、附建議答案、沒共識不動手 |
| 覆蓋範圍 | 整個開發生命週期，14 個技能 | 只做動手前那一段，1 個原語加 2 個入口 |
| 組合方式 | 技能互相呼叫，形成長鏈 | 原語被其他技能複用，形成短鏈 |
| 失敗防護 | 完成前驗證、系統化除錯、code review | 能查就查、共識確認才動手 |
| 知識管理 | 版本號、release notes、移植文件 | ADR、changeset、刻意不做清單 |
| 安裝形態 | plugin 加 marketplace，支援 11 種平台 | plugin 加 `npx skills add`，技能分桶 |
| 對你的要求 | 願意被中斷、分段核准設計 | 願意一題一題回答，接受被追問 |

---

## 六、什麼時候開哪一個

**情境一：從零做一個功能，而且會碰到多個檔案。** 開 Superpowers。它會先問你要什麼，給你設計，寫計畫，再動手。代價是你會被中斷幾次，需要分段核准。

**情境二：你心裡已經有做法，但怕有洞。** 開 `grill-me`。它會一題一題把你的假設挖出來。這種情況不要開 Superpowers 的完整流程，太重。

**情境三：既有程式碼庫要改架構。** 開 `grill-with-docs`，再走 `improve-codebase-architecture`。訪談過程會順便寫 ADR 與詞彙表，改完之後決策有紀錄。

**情境四：小修小補，改一個 typo 或調一個參數。** 兩個都別開。流程的價值在於處理複雜度，簡單的事硬套流程只是浪費。

判斷規則可以簡化成一句：**不確定要做什麼，先 Grilling；確定要做什麼但範圍大，才 Superpowers。**

---

## 七、怎麼確認自己真的懂了

### 三題自測

1. Superpowers 的開場掛鉤注入的是哪一份文件？為什麼是那一份，而不是全部 14 個技能？
2. `grilling` 為什麼要獨立成一個原語，而不是直接寫在 `grill-me` 裡？
3. Grilling 的 `.out-of-scope/question-limits.md` 拒絕了「設定提問上限」這個需求。你能說出它給的兩個理由嗎？

### 實驗一：讓自己的技能在開場被注入（約 30 分鐘）

目的：親手做一次掛鉤，理解「保證被執行」是怎麼做到的。

1. 開一個資料夾，建立 `.claude-plugin/plugin.json`，裡面至少要有 name 與 version。
2. 建立 `hooks/hooks.json`，註冊 SessionStart，指向你自己的腳本。
3. 腳本讀一個 `SKILL.md`，輸出 `{"hookSpecificOutput":{"additionalContext":"..."}}`。
4. 裝進 Claude Code，開新 session，看模型第一句話是否引用你寫的內容。
5. 失敗的話先檢查 JSON 跳脫。Superpowers 的 `session-start` 腳本裡有一段專門處理換行與引號跳脫的函式，可以照抄。

驗收標準：新開的 session 裡，模型能說出你注入的那句話。

### 實驗二：跑一次真實的 Grilling（約 30 分鐘）

目的：體感「一次一題」和「一次十題」的差別。

1. 挑一個你手上還沒開始做、但有點模糊的計畫。
2. 開 `grill-me`，認真回答每一題，不要跳過。
3. 全程把題目抄下來，包含模型給的建議答案。
4. 結束後檢查兩件事：哪一題問到了你原本沒想到的分支？哪一題的建議答案是錯的，而你要推翻它？

驗收標準：至少找到一個你原本沒想到的分支。如果一題都沒有，代表你的計畫已經夠清楚，下次可以直接開工。

---

## 附錄 A：用 4! 掃一次「我要怎麼用這兩包」

| 視角 | 過去 | 現在 | 未來 |
| --- | --- | --- | --- |
| 自己 | 過去靠口頭提醒模型「先想再寫」，每次都要重講 | 有 14 個現成技能可直接裝 | 把常用的幾條規則寫成自己的技能，不必每次重講 |
| 別人 | 上游作者各自踩過的平台坑，已經寫進腳本與 ADR | 兩包都有人在維護，版本持續更新 | 上游改版時，我的 Fork 要手動同步，需要決定多久看一次 |

四元素的角度：

- **Input data**：讀原始碼的時間，大約兩小時能看完主要檔案。
- **Input control**：要不要整套裝、只借概念、還是只抄某一條規則。這三種投入差很多。
- **Library**：真正會留下來的是「掛鉤注入」與「單題追問」這兩個模式，換到任何 agent 都能用。
- **Output**：一份自己的技能包，加上一套判斷什麼時候開流程的規則。

結論：先借規則，再借程式。整套裝下去會改變你每次工作的節奏，先小範圍試一個專案比較安全。

## 附錄 B：對應的思考習慣

| 習慣 | 在這份報告裡對應什麼 |
| --- | --- |
| #39 模型建構 | 把每一包拆成輸入、機制、輸出三層，換一個新外掛也能套 |
| #31 限制條件 | `.out-of-scope/` 與分桶發佈，用「不做什麼」看出設計意圖 |
| #29 可驗證性 | 每個說法都附檔案路徑，三題自測與兩個實驗可以自己驗 |
| #42 比較組 | 八軸對照表，兩邊用同一組軸線比較 |
| #46 可複製性 | 掛鉤注入與單題追問都是可搬到別的專案的模板 |
| #33 演算法 | 決策樹逐節點遍歷、一次一題的依賴排序 |

## 參考檔案

- `superpowers/.claude-plugin/plugin.json`
- `superpowers/hooks/hooks.json`、`hooks/session-start`、`hooks/run-hook.cmd`
- `superpowers/skills/using-superpowers/SKILL.md`
- `superpowers/skills/brainstorming/SKILL.md`
- `superpowers/skills/verification-before-completion/SKILL.md`
- `superpowers/README.md`、`docs/porting-to-a-new-harness.md`
- `grill_me_skills/.claude-plugin/plugin.json`
- `grill_me_skills/skills/productivity/grill-me/SKILL.md`
- `grill_me_skills/docs/productivity/grilling.md`
- `grill_me_skills/.agents/adr/0002-ship-as-a-claude-code-plugin.md`
- `grill_me_skills/.out-of-scope/question-limits.md`
