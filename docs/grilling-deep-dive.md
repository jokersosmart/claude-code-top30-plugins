# Grilling 深入拆解：把需求澄清變成一棵可走完的決策樹

寫給自己看的第二份，先專心看 Grilling，Superpowers 之後再單獨處理。這份比前一份的合併版深，會逐條拆規則、反推寫作手法、給一份可以直接用的自製版本，最後列限制。

資料來源：`jokersosmart/grill_me_skills`，上游 mattpocock/skills，版本 1.2.0，2026-12-02 以 `git clone --depth 1` 取得。引用都附檔案路徑。

---

## 0. 一頁讀完

**一句話**：Grilling 把需求澄清變成一棵決策樹，一次只走一個節點，直到你和模型對「要做什麼」有同一份理解。

**它做什麼**：只做訪談。不寫程式，不寫規格，不產生工單。那些是 `to-spec`、`to-tickets`、`implement` 的事。

**為什麼有效**：把一次十題的認知負荷，換成一次一題的決策節奏。每題附上模型的建議答案，你的工作從「想答案」變成「確認或推翻」。能查的事實它自己查，決策留給你。

**怎麼用**：有程式碼庫走 `/grill-with-docs`，訪談過程會留下 `CONTEXT.md` 與 ADR；沒有程式碼庫走 `/grill-me`，訪談完就結束，什麼都不留。

**最大的限制**：它保證你們想的一樣，不保證想的是對的。對齊是必要條件，正確性要另外驗證。

---

## 1. 五條規則，逐條拆

`grilling` 的 SKILL.md 正文只有六段，全部加起來約 150 個英文字。每一段都對應一種失敗模式，沒有一句是裝飾。原文如下：

```text
Interview me relentlessly about every aspect of this until we reach a shared understanding.
Walk down each branch of the decision tree, resolving dependencies between decisions one-by-one.
For each question, provide your recommended answer.
Ask the questions one at a time, waiting for feedback on each question before continuing.
Asking multiple questions at once is bewildering.
If a *fact* can be found by exploring the environment (filesystem, tools, etc.), look it up rather than asking me.
The *decisions*, though, are mine — put each one to me and wait for my answer.
Do not act on it until I confirm we have reached a shared understanding.
```

### 規則一：一次一題

> Ask the questions one at a time, waiting for feedback on each question before continuing.

為什麼重要：需求澄清的每一題都有依賴關係。你對「這個功能給誰用」的回答，會決定下一題該問權限還是問通知。一次丟十題，等於要你在還沒長出來的樹上，一次回答十個不同深度的節點。你只能給表面答案，模型也只能拿到表面答案。

`docs/productivity/grilling.md` 補了一句更直白的話：一題一題問，因為後面的問題長什麼樣，取決於前面怎麼答。一次丟一大堆，會把讓訪談收斂的結構弄丟。

反例：一份十題的清單，你大概會挑好回答的三題寫，剩下七題草草帶過。模型拿到的資訊量，比問三題還少。

### 規則二：每題附建議答案

> For each question, provide your recommended answer.

這條做兩件事。

第一，降低你的決策成本。你不用從空白開始想，只要判斷「這個建議對不對」。確認比生成便宜太多。

第二，逼模型先做功課。要給建議，就得先讀懂你的需求與程式碼。這讓「問問題」這件事本身帶有推力，模型不能靠空白問題把工作丟回給你。

### 規則三：事實它查，決策你決定

> If a *fact* can be found by exploring the environment, look it up rather than asking me. The *decisions*, though, are mine.

這是整個技能的哲學核心：把「可查的事實」與「不可查的偏好」分開。

事實：這個專案用哪個框架、有沒有現成的認證模組、資料表長什麼樣。這些模型讀檔案就有答案，問你只是浪費你的注意力。

決策：這個功能要不要支援多租戶、錯誤訊息要給使用者看到什麼程度、先做哪一半。這些沒有標準答案，只有你的判斷。

判斷界線抓錯的後果很具體。問太多事實，你會覺得它在偷懶；自己決定太多偏好，你會覺得它擅自作主。

### 規則四：沒共識不動手

> Do not act on it until I confirm we have reached a shared understanding.

一個明確的結束條件。訪談的目的在於讓雙方對齊，題數多寡無關緊要。沒有這條，模型會在你回答到第七題時忍不住開始寫程式。

這條和 Superpowers 的 HARD-GATE 是同一個思路，只是用在更早的位置。

### 規則五：不設題數上限

這條不在 SKILL.md 裡，寫在 `.out-of-scope/question-limits.md`。有人提議加一個可設定的提問上限，維護者拒絕了，理由有兩個。

有的計畫三題就夠，有的要五十題。固定上限對難題是草草收尾，對簡單題是莫名其妙的限制。

想停就用人話喊停。文件寫得很清楚：你可以隨時中止並接受目前的計畫狀態，也可以叫模型收尾、摘要、往下走。控制介面是自然語言，數字上限只會讓訪談變笨。

把「拒絕什麼、為什麼拒絕」寫成檔案，這個做法本身值得學。它讓後來的貢獻者不用重複提同樣的建議。

### 規則六，隱含的：沿依賴順序走

> Walk down each branch of the decision tree, resolving dependencies between decisions one-by-one.

這是最容易被忽略、卻最關鍵的一條。一次一題只是形式，真正的內容是「按依賴順序走」。

決策樹的遍歷有兩種寫法。廣度優先，一層一層問完；深度優先，一條分支走到底再回頭。Grilling 用的是後者：先問「這件事要解決什麼」，答案出來後，才決定下一題是問範圍還是問資料來源。上一題的答案會改變下一題，這才是「決策樹」這四個字的重量。

沒有這條，一次一題會退化成隨機抽題。

## 1.5 五條之外：散在整個 repo 的規則

五條只寫在 `grilling` 的 SKILL.md 裡。真正的規則體系分散在十多個檔案，每個檔案負責一種情境。忽略這些，會以為 grilling 只是「一次問一題」那麼簡單。

| 檔案 | 補上的規則 |
| --- | --- |
| `docs/productivity/grilling.md` | 決策樹的完整說明、單一真相來源、兩個前門的分工 |
| `docs/engineering/grill-with-docs.md` | 詞彙即時寫入 `CONTEXT.md`、ADR 只寫少數幾條、詞彙表保持純詞彙 |
| `skills/engineering/triage/SKILL.md` | 先驗證說法再訪談、把「目前已確認」寫進 needs-info、續談不重問已解決的題 |
| `skills/engineering/wayfinder/SKILL.md` | 訪談是一種工單類型、先定目的地再廣度掃、代使用者回答即失格 |
| `skills/engineering/improve-codebase-architecture/SKILL.md` | 選定候選後進訪談迴圈、邊聊邊更新領域模型 |
| `skills/in-progress/batch-grill-me/SKILL.md` | 每輪問完「前緣」全部問題、事實派 subagent 查、前緣清空才算完成 |
| `skills/in-progress/loop-me/SKILL.md` | 只產出 workflow 規格、完成標準是實作者不用再問 |
| `.out-of-scope/question-limits.md` | 不設題數上限，用自然語言喊停 |
| `.agents/invocation.md` | 使用者觸發的技能不能呼叫另一個使用者觸發的技能 |

### 四個值得單獨記的細節

**ADR 的寫入門檻。** `grill-with-docs` 的規則是三個條件同時成立才寫 ADR：難以復原、沒有背景會讓人意外、來自真正的取捨。文件明講多數 session 只會產出更精確的詞彙表，ADR 很少或沒有，這是預期的樣子。這條擋住了「什麼都寫成 ADR」的衝動。

**triage 的先驗證後訪談。** 對外部回報的問題，先重現 bug 或跑 PR 的測試，確認說法成立，再開始訪談。順序反過來，你會花二十分鐘問清楚一個根本重現不出來的問題。

**wayfinder 的廣度優先。** 訪談在 wayfinder 裡有兩種模式。第一種先定目的地，第二種廣度優先，一次掃整個空間找出可動的決策，不在任何一條分支上鑽深。同一套技巧，換一種遍歷順序，解決的問題就不一樣。

**batch-grill-me 的分輪模式。** 這是 in-progress 的變體，做法完全不同：每輪把「前緣」問完。前緣是所有前置條件已解決的問題，一輪問一批，編號並附建議答案，等你答完再算下一輪前緣。事實類問題派 subagent 去查，不阻塞其他問題。完成條件是前緣清空。

這個變體值得注意，因為它放寬了「一次一題」的鐵律。原版的理由是單題能讓後續問題依答案長出來，分輪版本保留這個依賴關係，只把同一層的問題合併。代價是每輪的認知負荷變高。

---

## 2. 為什麼寫得這麼短：從 `writing-great-skills` 反推

這個 repo 自己有一份技能寫作指南，叫 `writing-great-skills`。把它和 `grilling` 放在一起看，會發現 `grilling` 就是那份指南的範例。

### 原則一：可預測性優先於完整性

指南開頭寫：技能存在的目的，是從一個隨機系統裡逼出確定性。根德性是「可預測」，也就是每次跑同樣的流程，輸出不要求一樣。

套用在 grilling 上：它不承諾問出哪些問題，只承諾「一次一題、附建議、按依賴順序」這個流程每次都一樣。流程固定，內容才能依你的答案長出來。

### 原則二：薄殼與原語分離

`grill-me` 的全文只有六行：

```text
---
name: grill-me
description: A relentless interview to sharpen a plan or design.
disable-model-invocation: true
---
Run a `/grilling` session.
```

技巧都放在 `grilling` 裡，`grill-me` 只負責當入口。這樣改一次技巧，所有入口一起受益，行為不會漂移。

指南把這件事講成「單一真相來源」：一個意思只放在一個地方，改行為只要改一個地方。

### 原則三：兩種技能，兩種成本

指南把技能分兩類，用不同成本換不同效果。

| 類型 | 觸發方式 | 付什麼成本 | 適合什麼 |
| --- | --- | --- | --- |
| 模型可觸發 | 描述留在 context，模型自己判斷要不要用 | context load，每回合都佔用視窗 | 需要模型自己想到，或其他技能要呼叫它 |
| 使用者觸發 | 只有你打字叫它，其他技能也叫不到 | cognitive load，靠你記住它存在 | 只在你想用時才用 |

`grill-me`、`grill-with-docs`、`to-spec`、`to-tickets` 全部標了 `disable-model-invocation: true`，屬於使用者觸發。`grilling` 與 `domain-modeling` 沒有標，屬於模型可觸發。

這個分法很清楚：入口由你決定何時開，技巧由模型在需要時呼叫。你不需要記住 22 個技能，記住兩個入口就夠。

### 原則四：leading word 與 no-op 測試

指南提到兩個技巧，`grilling` 都用了。

**leading word**：用一個模型本來就懂的字，錨定一整片行為。這裡選的是 relentless，搭配技能名稱 grill。同一個字出現在技能名、描述、你的指令裡，觸發率會提高。

**no-op 測試**：一句話如果模型預設就會照做，寫了等於沒寫，還佔 token。`grilling` 沒寫「請仔細思考」「要問得深入」這類話，它寫的是可觀察的行為：一次一題、附建議答案、先查事實。

還有一個更細的判斷：指南說「用禁止句會反噬」。你寫「不要一次問十題」，反而把「一次問十題」講出來了。所以原文寫的是正面行為：「一次問一題，等回饋再繼續」。

### 我的推論

以下是我的推論，不是原文：`grilling` 的六段文字，剛好對上六種失敗模式。急著動手對上規則四，一次丟一堆對上規則一，問你查得到的東西對上規則三，空泛問題對上規則二，隨機抽題對上規則六，題數僵化對上規則五。寫技能的人先列出失敗模式，再為每一個寫一條可執行的指令，多餘的字全部砍掉。

這個方法可以直接搬。下次我要寫技能，先列「模型在這件事上會怎麼搞砸」，再為每一種寫一條規則。

---

## 3. 檔案與發佈機制

### 分桶與白名單

`skills/` 底下六個桶，只有兩個會發佈。

| 桶 | 技能數 | 是否發佈 |
| --- | --- | --- |
| engineering | 17 | 是 |
| productivity | 5 | 是 |
| in-progress | 9 | 否 |
| deprecated | 4 | 否 |
| misc | 4 | 否 |
| personal | 2 | 否 |

`plugin.json` 用陣列把 22 個技能逐一路徑列出，其餘完全不曝光。好處是草稿、退役、私人技能可以跟正式技能放在同一個 repo，卻不會被裝進使用者環境。你不用另開一個 repo 藏東西。

### 三種安裝方式

| 方式 | 指令 | 特性 | 適合 |
| --- | --- | --- | --- |
| skills.sh | `npx skills add mattpocock/skills` | 把技能檔複製進你的專案，可改 | 想改內容、想跟專案一起版控 |
| plugin | `/plugin marketplace add mattpocock/skills` | 唯讀、隨上游更新 | 只想用，不想維護 |
| 直接 clone | `git clone` 後手動指向技能目錄 | 完全自己控制 | 要讀原始碼、要實驗 |

### 為什麼先只出 Claude Code 的 plugin

`.agents/adr/0002-ship-as-a-claude-code-plugin.md` 記錄了這個決定。

Claude Code 的 `plugin.json` 可以接受技能路徑陣列，所以能精準列出兩個桶的 22 個技能。Codex 只接受單一路徑字串，指向 `skills/` 會連草稿與退役技能一起帶進去。

文件還寫了兩個被測試後否決的替代方案：用符號連結整理一個扁平目錄，安裝時符號連結會被丟掉，技能變成空的。這個細節只有真的動手做過才會知道。

---

## 4. 在整個工作流的位置

![Grilling 在整個工作流的位置](grilling-workflow.png)

`ask-matt` 用一組詞描述整個技能地圖：主流程、上匝道、底層詞彙、跨 session 工具、獨立技能。這個分法比「22 個技能」好用得多，它先給你一張地圖，再讓你查細節。

### 主流程：想法到上線

1. `grill-with-docs` 把想法問清楚，順手留下 `CONTEXT.md` 與 ADR。沒有程式碼庫就用 `grill-me`。
2. 遇到「光靠講沒辦法確定」的問題，繞去 `prototype` 寫一支拋棄式程式回答它，前後用 `handoff` 把 context 帶過去、帶回來。
3. 一次做得完就直接 `implement`。做不完就先 `to-spec` 寫規格，再 `to-tickets` 切成垂直切片工單，每張工單宣告自己被誰卡住，然後一張一張 `implement`。

### 上下文衛生

文件裡有一條很容易被忽略的規則：第一步到第三步要在同一個沒被打斷的 context 裡走完，`to-tickets` 之前不要 compact、不要清空。這樣訪談、規格、工單都建立在同一份思考上。

上限是所謂的 smart zone，大約 12 萬 token。快到了就 `handoff`，換一個新 thread 繼續，不要在退化的狀態下硬撐。

### 上匝道與其他零件

- **上匝道**：`triage` 處理外部來的 bug 與需求，`diagnosing-bugs` 處理難查的 bug，`wayfinder` 處理太霧的大工程。三者最後都匯入主流程。
- **底層詞彙**：`domain-modeling` 管領域語言，`codebase-design` 管模組形狀。平常由上面的技能拉進來，詞不精確時可以單獨叫。
- **跨 session**：`handoff` 是分岔，開新 session 讀那個檔；`compact` 是接續，留在同一個對話裡摘要。文件寫得很清楚：階段之間用 compact，階段中間不要。
- **獨立技能**：`grill-me`、`prototype`、`research`、`teach`、`writing-great-skills`。

---

## 5. 從零做一個自己的追問技能

目標：做一個中文版，規則照 `grilling`，但加上你要的東西。以下五步，約 40 分鐘。

### 步驟一：定義邊界

先寫下這個技能只做什麼。範例：只做訪談，不寫程式、不寫檔案、不查外部網路。邊界寫清楚，模型才不會中途跑去實作。

### 步驟二：決定觸發方式

如果你希望模型在你說「幫我確認一下這個計畫」時自己想到它，就不要加 `disable-model-invocation`，並在 description 寫滿觸發詞。如果你只想手動叫，就加上這個欄位，description 寫給人看。

### 步驟三：寫本體

把下面這段存成 `~/.claude/skills/my-grill/SKILL.md`，改掉名稱就能用。

```markdown
---
name: my-grill
description: 用一題一題的追問，把計畫或設計問到雙方理解一致。當使用者想壓力測試自己的想法，或說「幫我盤一下」「先問我」時使用。
---

針對這件事，一次問我一題，直到我們對要做什麼有同一份理解。

1. 沿決策樹走，先解決被依賴的決策，再問依賴它的決策。
2. 每題附上你建議的答案，並用一句話說明理由。
3. 一次只問一題，等我回答再問下一題。一次丟多題會讓我只能給表面答案。
4. 事實類的問題自己去查檔案與工具，決策類的問題留給我。
5. 我確認雙方理解一致之前，不要開始實作、不要寫檔案。

開場先列三行：你已經從環境確認的事實、你判斷最關鍵的三個未知、你建議從哪一題開始。
```

### 步驟四：放對位置

- 個人用：`~/.claude/skills/my-grill/SKILL.md`，所有專案都能用。
- 專案用：專案裡的 `.claude/skills/my-grill/SKILL.md`，跟程式碼一起版控。
- 要分享：包成 plugin，加 `plugin.json` 與 `marketplace.json`。

### 步驟五：驗收

用三個案例測，每個都要符合預期。

| 案例 | 預期行為 |
| --- | --- |
| 給一個模糊的點子 | 第一題問目的或使用者，不問實作細節 |
| 問到一半你改口 | 重新評估剩下的分支，不照原路線硬走 |
| 你回答「都可以」 | 給出建議並說明取捨，不重複問同一題 |

驗收標準：整場訪談沒有出現一次兩題以上的問題，也沒有在你確認前動手。

---

## 6. 給自己的版本加三樣東西

原版故意精簡，以下三個改良是為了解決長訪談的實際問題。原版沒有這些，因為作者要的是通用原語。

### 改良一：開場先列已知事實

長訪談最煩的是重問。開場先讓模型列出「已從環境確認的事實」，你能立刻看出它有沒有讀懂你的專案，也能避免後面重複問。

### 改良二：每十題摘要一次

訪談超過十題，雙方都容易漂移。每十題請模型用五行摘要目前確認了什麼、還卡在哪，你可以中途修正方向。

### 改良三：結束時產出決策紀錄

訪談的產出是一份決策紀錄：決策、理由、被否決的選項、還沒解決的問題。這份紀錄可以直接餵給 `to-spec`，或存成專案的 ADR。沒有這一步，訪談的價值只留在對話裡，換一個 session 就沒了。

### 停損條件

三題內沒有出現任何新資訊，就收尾。模型在繞圈，繼續問只是延長對話。

---

## 7. 限制與失敗模式

| 失敗模式 | 長什麼樣 | 怎麼處理 |
| --- | --- | --- |
| 對齊不等於正確 | 你們對一份錯的計畫達成共識 | 訪談後用 `prototype` 或小規模實驗驗證關鍵假設 |
| 沒有程式碼庫 | 事實查不到，模型退化成一直問你 | 改用 `grill-me`，並主動提供背景檔案 |
| 模型不會自己觸發 | 你以為它會用，結果沒用 | 選 model-invoked，或把觸發詞寫進 description |
| 建議答案錨定你 | 你順著建議答，沒真的想過 | 遇到重要決策，先自己寫答案再看建議 |
| 長訪談疲勞 | 二十題後你開始隨便答 | 用改良二的摘要，或直接喊停 |
| 依賴順序判斷錯 | 問了一堆無關分支 | 開場先確認「最關鍵的三個未知」 |

還有一個結構性的限制：`grill-me` 標了 `disable-model-invocation`，代表模型不會自己跳出來訪談你。你必須記得叫它。這是用認知負荷換 context 空間的取捨，不是缺陷。

---

## 8. 驗收清單

讀完這份，你應該能回答下面六題。答不出來的，回去看對應章節。

1. 為什麼一定要一次一題？用決策樹的依賴關係解釋。
2. 「事實它查、決策你定」的分界線在哪？舉一個抓錯的例子。
3. `grill-me` 為什麼只有六行？
4. `disable-model-invocation` 拿掉了什麼、換到了什麼？
5. 訪談結束後應該留下什麼，才能讓下一個 session 接得上？
6. 什麼情況下該停下來，不要再問？

---

## 附錄：原文與翻譯對照

| 原文 | 翻譯 |
| --- | --- |
| Interview me relentlessly about every aspect of this until we reach a shared understanding. | 針對每個面向追問到底，直到雙方理解一致。 |
| Walk down each branch of the decision tree, resolving dependencies between decisions one-by-one. | 沿決策樹逐支走，一次解決一個決策依賴。 |
| For each question, provide your recommended answer. | 每題附上你建議的答案。 |
| Ask the questions one at a time, waiting for feedback on each question before continuing. | 一次問一題，等回饋再繼續。 |
| Asking multiple questions at once is bewildering. | 一次丟多題會讓人無所適從。 |
| If a fact can be found by exploring the environment, look it up rather than asking me. The decisions, though, are mine. | 事實自己查，決策留給我。 |
| Do not act on it until I confirm we have reached a shared understanding. | 我確認理解一致前，不要動手。 |

## 參考檔案

- `grill_me_skills/skills/productivity/grilling/SKILL.md`
- `grill_me_skills/skills/productivity/grill-me/SKILL.md`
- `grill_me_skills/skills/engineering/grill-with-docs/SKILL.md`
- `grill_me_skills/skills/engineering/ask-matt/SKILL.md`
- `grill_me_skills/skills/productivity/writing-great-skills/SKILL.md`
- `grill_me_skills/skills/engineering/domain-modeling/SKILL.md`
- `grill_me_skills/docs/productivity/grilling.md`
- `grill_me_skills/.claude-plugin/plugin.json`
- `grill_me_skills/.agents/adr/0002-ship-as-a-claude-code-plugin.md`
- `grill_me_skills/.out-of-scope/question-limits.md`
- `grill_me_skills/CONTEXT.md`
