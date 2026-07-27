# TAROT CURRICULUM — MASTER SYLLABUS v3
### Handoff package for downstream curation agent

**Status:** Structurally complete, content-incomplete
**Format:** 30 weeks, single continuous track, absolute beginner → professional practitioner
**Language of instruction:** 繁體中文(台灣)
**Base deck:** Rider-Waite-Smith(Marseille & Thoth as comparison only)

---

# PART 0 — AGENT HANDOFF BRIEF

## 0.1 What you are receiving

A curriculum whose **sequencing is derived from a knowledge dependency graph**, not from topic convenience. The week order is not arbitrary and is not stylistic preference. Section 1 contains the machine-readable graph. Every week is bound to one or more node IDs.

## 0.2 Your job

| Do | Do not |
|---|---|
| Write lesson scripts, examples, exercises | Reorder weeks without running the check in §0.4 |
| Expand each week's `content` bullets into full teaching material | Merge Level boundaries |
| Produce assessment items against the rubric in §5 | Add new theory after W22 |
| Resolve the open decisions in §8 | Remove the reading-log mechanism (§4) |
| Localize astrology/Hebrew terminology | Move `ETH` (ethics) later than W5 for first exposure |
| Flag any node whose prereqs you find insufficient | Introduce `DEC` (decans) before `AST` seeding is complete |

## 0.3 Hard invariants (violating any of these breaks the design)

1. **No node may be scheduled before all of its prereq nodes.** See §1.
2. **W23–W30 introduce zero new theory.** Difficulty in the final段 comes from performance, not comprehension.
3. **Scaffold removal is announced in W1 and executed on schedule.** See §3.
4. **First real reading happens no later than W5.** Retention depends on it.
5. **Ethics is seeded W5, not deferred to W23.** `ETH` has no tarot prerequisites — deferring it wastes free scheduling capacity.
6. **`PTH` (Hebrew letters / paths) is non-assessed.** It is a graph leaf; nothing downstream depends on it.
7. **Historical honesty clauses are non-negotiable.** See §7.

## 0.4 Change protocol

Before moving any week `W_x` containing node `N`:

```
for each prereq P of N:
    if week_of(P) >= new_week_of(N):
        REJECT the move
for each dependent D of N:
    if week_of(D) <= new_week_of(N):
        REJECT the move
```

If you must violate this, document the violation and the compensating scaffold.

---

# PART 1 — KNOWLEDGE DEPENDENCY GRAPH

## 1.1 Node table

| ID | Node | Prereqs | Type | Fan-out | Week |
|---|---|---|---|---|---|
| `OBS` | 圖像觀察 | — | root | 3 | 1–2 |
| `ELE` | 四元素 | — | root · **bottleneck** | 4 | 3 |
| `NUM` | 數字階段 | — | root | 2 | 4, 7 |
| `ETH` | 執業倫理 | — | root · external | 3 | 5, 23–24 |
| `AST` | 占星基礎 | — | root · external | 1 | 5, 9–11 (drip) |
| `MIN` | 小牌推導 | `ELE` `NUM` | **bottleneck** | 5 | 8 |
| `MAJ` | 大牌原型 | `OBS` | | 4 | 9–11 |
| `WLD` | 四界與十階 | `ELE` `NUM` | | 1 | 7, 13 (seed) |
| `REV` | 逆位系統 | `MIN` `MAJ` | | 1 | 12 |
| `SPR` | 牌陣語法 | `MAJ` `MIN` | | 3 | 13 |
| `QST` | 問題設計 | `SPR` `ETH` | | 1 | 14 |
| `CRT` | 宮廷牌 | `MIN` `ELE`² | **choke point** | 1 | 15–16 |
| `NAR` | 敘事整合 | `SPR` `CRT` | | 2 | 17 |
| `ICO` | 圖像考據 | `OBS` `MAJ` | | 0 | 18 |
| `TOL` | 生命之樹 | `WLD` | | 2 | 19 |
| `PTH` | 路徑與字母 | `TOL` `MAJ` | **leaf · optional** | 0 | 20 |
| `DEC` | 旬星對應 | `AST` `MIN` | deepest chain | 1 | 21 |
| `DIG` | 元素尊卑 | `SPR` `ELE` | | 1 | 22 |
| `ARB` | 多系統仲裁 | `DEC` `TOL` `DIG` `NAR` | confluence | 1 | 22 |
| `PRA` | 執業能力 | `NAR` `ETH` `QST` | terminal | 0 | 25–30 |

`ELE`² = requires recursive (two-level) mastery of `ELE`, not first-level. This is why `CRT` breaks students.

## 1.2 Critical path

```
ELE ──▶ MIN ──▶ CRT ──▶ NAR ──▶ ARB
 W3     W8     W15-16   W17     W22
```

Depth 5. **This chain sets the floor on course length.** Compression must target off-path nodes (`MAJ`, `ICO`, `PTH`) only.

Secondary chain: `AST → DEC → ARB` — shorter in hops but requires long parallel drip because `AST` is external.

## 1.3 Scheduling consequences

- `ETH` and `AST` have zero tarot prereqs → **fully free to schedule**. Both are placed early and cheaply.
- `ELE` fan-out = 4 → teaching it badly poisons four downstream branches. Over-invest here.
- `PTH` fan-out = 0 → **safe to cut entirely** if runtime is constrained.
- `ICO` fan-out = 0 → also cuttable, but has high engagement value. Cut `PTH` first.
- `CRT` requires `ELE`² → remediation for court-card failure is *going back to elements*, not more court cards.

---

# PART 2 — WEEK-BY-WEEK SYLLABUS

Schema per week:
`WEEK · TITLE · nodes · load · objective · content · deliverable · risk`

---

## LEVEL 1 — 能讀(W1–6)
**Exit capability:** Can perform a fluent, ethically bounded 3-card reading for a friend.
**Design note:** No correspondence systems taught in this level. The only goal is that nobody leaves by week 3.

### W1 · 開機
- **nodes:** `OBS`(intro) · **load:** 2h
- **objective:** 建立最小操作能力與心理安全感
- **content:** 三種立場(占卜/心理映照/敘事工具),不強迫選邊 · 誠實歷史速講 15 分鐘 · 洗牌切牌開牌實務 · **發下完整 78 張速查表 + 公告拆除時間表**
- **deliverable:** 每日一張,只寫「我看到什麼」,禁止查書
- **risk:** low

### W2 · 讀圖,不讀字
- **nodes:** `OBS` · **load:** 2h
- **objective:** 觀察力先於記憶力
- **content:** 遮牌名觀察訓練(人物/姿態/視線/色彩/背景/重複符號)· 圖像描述→感受→聯想 三步法
- **deliverable:** 三張牌純畫面說故事,禁查牌義
- **risk:** low

### W3 · 四個牌組的人格 ⚠️ BOTTLENECK
- **nodes:** `ELE` · **load:** 2h
- **objective:** 建立四元素體感 —— **本週為全課扇出最高節點,配置最好的教學資源**
- **content:** 火水風土的體感語言(急躁/流動/銳利/沉重)· 權杖=想做的事、聖杯=感覺、寶劍=想法、錢幣=實際狀況 · 一句話版本先給,精確版本 W9 修正
- **deliverable:** 把自己一週的煩惱分到四牌組
- **risk:** **high** — 學生體感「沒學到東西」。以 W5 的成就感補償。

### W4 · 數字的節奏感
- **nodes:** `NUM` · **load:** 2h
- **objective:** 建立「數字是過程階段」的直覺
- **content:** 只講 1(開始)/ 5(卡住)/ 10(結束)三個錨點,中間留白
- **deliverable:** 找出四張「五」,說它們各卡在哪裡
- **risk:** **high** — 內容量刻意稀薄,需明示這是設計而非偷懶

### W5 · 第一次完整解讀
- **nodes:** `ETH`(seed) `AST`(seed) · **load:** 2h
- **objective:** 製造第一次成就感
- **content:** 三張牌流程:問題→抽牌→觀察→串聯→收尾 · **倫理第一課:不碰醫療/法律/懷孕/生死/他人隱私,四句轉介話術背熟** · 一句話帶過「每張小牌背後對應一段星空」(`AST` 第一滴,不展開)
- **deliverable:** 為自己解讀一次,寫入解讀日誌(簡版兩行)
- **risk:** low

### W6 · 給別人讀
- **nodes:** — · **load:** 2h
- **objective:** 跨過「對真人開口」的門檻
- **content:** 緊張處理 · 開場與收尾話術 · 「我不知道」怎麼說
- **deliverable:** **錄音**(非錄影)完整三張牌解讀,存檔至 W30 重聽
- **risk:** medium — 門檻刻意設為錄音,錄影會勸退

---

## LEVEL 2 — 讀得準(W7–14)
**Exit capability:** Handles 5–10 card spreads with structure rather than guesswork.

### W7 · 數字 1–10 完整版
- **nodes:** `NUM` `WLD`(seed) · **load:** 3h
- **content:** 十階敘事弧:種子→分化→綜合→穩定→危機→調和→考驗→動能→極致→溢出 · 為何 4 穩定而 8 躁動 · 為何 5 在四牌組面貌各異 · 一句話埋線:這十階對應一個古老的十階結構
- **deliverable:** 十階自述表
- **risk:** low

### W8 · 推導引擎啟動 ⚠️ BOTTLENECK
- **nodes:** `MIN` · **load:** 4h
- **objective:** 從記憶轉為推導 —— **課程的樞紐週**
- **content:** 數字 × 元素 = 40 張小牌,當場推導禁查書 · 對照速查表建立「落差清單」· 落差通常集中在 5 寶劍、7 錢幣、8 聖杯 —— **明確告訴學生這些要等 W21 才解得漂亮(埋線)**
- **deliverable:** 個人落差清單(W21 回收使用)
- **scaffold:** 🔒 **收回小牌速查表**,改發「推導路徑卡」
- **risk:** **high** — 收表焦慮。事前預告 + 路徑卡緩衝。

### W9 · 大阿爾克那(上)0–7
- **nodes:** `MAJ` `AST`(drip) · **load:** 3h
- **content:** 固定模板:圖像→元素/數字→實務→陰影面→常見誤讀 · 愚人的懸置 · 魔術師與女祭司的軸線 · 皇帝與教皇的兩種權威 · 每張牌點出對應星座/行星,**只點名不解釋**
- **deliverable:** 8 張牌模板卡
- **risk:** low

### W10 · 大阿爾克那(中)8–14
- **nodes:** `MAJ` `AST`(drip) · **load:** 3h
- **content:** 正義/力量編號互換的黃金黎明理由 · 隱者、命運之輪、吊人的「停頓三張」· **死神與塔的去污名化教學:怎麼講才不嚇到來訪者**
- **risk:** low

### W11 · 大阿爾克那(下)15–21
- **nodes:** `MAJ` `AST`(drip) · **load:** 3h
- **content:** 惡魔的成癮結構 · 星月日的意識三階 · 審判與世界的收束 · 大牌密度診斷
- **scaffold:** 🔒 **收回大牌速查表**
- **risk:** medium

### W12 · 逆位:選一套,簽下去
- **nodes:** `REV` · **load:** 3h
- **content:** 五系統(阻塞/內化/過度/延遲/不用)· 各自優缺與適用情境
- **deliverable:** **書面選定一套並簽署**,剩餘課程不得混用
- **risk:** low

### W13 · 牌陣是句法,不是模板
- **nodes:** `SPR` `WLD`(seed 2) · **load:** 4h
- **content:** 位置=語法角色(主詞位/動詞位/修飾位/時間位)· 三張牌的 12 種位置設計 · 為何凱爾特十字對初學者是災難 · 埋線:四牌組其實對應四個「世界層級」
- **deliverable:** 自製三張牌陣 × 3 種語意
- **risk:** low

### W14 · 問題設計學
- **nodes:** `QST` · **load:** 4h
- **content:** 壞問題→好問題重寫工作坊 · 是非題/時間題/他人心意題的改寫策略 · 該拒絕的問題清單
- **deliverable:** **出口成果** — 自設 6 張牌陣,為真人解讀,錄影
- **risk:** low

---

## LEVEL 3 — 讀得深(W15–22)
**Exit capability:** Multi-system integration with explicit arbitration.
**Design note:** 最陡的一段。前面所有埋線在此收攏。

### W15 · 宮廷牌(上):它到底是誰 ⚠️ CHOKE POINT
- **nodes:** `CRT` · **load:** 4h
- **content:** 四種讀法(具體人物/個性面向/事件能量/行動建議)· **抽牌前就決定用哪一種** · 「這張牌是誰」判定樹
- **risk:** **high** — 若學生撞牆,**回頭補 `ELE`,不要加課宮廷牌**

### W16 · 宮廷牌(下):元素中的元素
- **nodes:** `CRT` · **load:** 5h
- **content:** 侍者=土/騎士=火/皇后=水/國王=風 · 16 格元素矩陣:火中之水 → 推導聖杯騎士完整性格 · 健康型/失衡型/陰影型三態 · 性別框架的現代拆解 · 托特系統換算
- **deliverable:** 16 格矩陣自填 + 小組互測
- **risk:** **high**

### W17 · 敘事整合
- **nodes:** `NAR` · **load:** 5h
- **content:** 從逐張講升級到一段話說完整副牌 · 視覺流動法(視線方向/元素比例/色彩重量)· 主線牌挑選
- **scaffold:** 🔒 **課堂練習不得看任何筆記**
- **risk:** medium

### W18 · 圖像考據
- **nodes:** `ICO` · **load:** 4h · **cuttable if runtime constrained**
- **content:** Pamela Colman Smith 的視覺來源:Sola Busca 牌組、象徵主義劇場、文藝復興寓意畫 · 榮格的原型/共時性/投射,及其被濫用之處
- **risk:** low

### W19 · 生命之樹
- **nodes:** `TOL` · **load:** 5h
- **content:** 10 sephiroth ↔ 數字牌:**W7 的十階敘事正式對上結構** · 四界 ↔ 四牌組:W13 的埋線展開 · 為何四張「七」全帶「不穩定的勝利」· 明講這是黃金黎明的建構
- **risk:** medium

### W20 · 22 條路徑與希伯來字母
- **nodes:** `PTH` · **load:** 4h · **NON-ASSESSED · graph leaf · first to cut**
- **content:** 大牌↔字母↔路徑三重對應 · 三母/七雙/十二單字母分層
- **risk:** **high** — 明確宣布本週不列入評量,允許「聽懂但暫時用不上」

### W21 · 36 旬星 —— highest ROI week
- **nodes:** `DEC` · **load:** 5h
- **content:** 黃道 360°÷10°=36 旬 ↔ 小牌 2–10 · 行星×星座=牌 · **回收 W8 的落差清單**:寶劍五=金星在水瓶→「以不光彩手段取得的表面勝利」
- **deliverable:** 落差清單全數消解
- **risk:** low(依賴已備齊)

### W22 · 元素尊卑與系統仲裁
- **nodes:** `DIG` `ARB` · **load:** 5h
- **content:** 完整 elemental dignities 運算 · 三大體系衝突時的優先序判準 · **何時該關掉所有對應、只讀圖**
- **deliverable:** **出口成果** — 同一 7 張牌陣寫「純圖像版/純旬星版/整合版」三份 + 取捨說明
- **note:** v1 誤將 `DIG` 置於 W4。學生需先有「牌與牌會互相影響」的實際困惑。

---

## LEVEL 4 — 讀得對得起人(W23–30)
**⛔ NO NEW THEORY IN THIS LEVEL.** Difficulty comes from performance quality only.

### W23 · 倫理框架
- **nodes:** `ETH` `PRA` · **load:** 4h
- **content:** 執業紅線完整版與灰色地帶 · 命定論 vs 能動性 · 知情同意/退費/紀錄保存與刪除

### W24 · 脆弱個案
- **nodes:** `ETH` `PRA` · **load:** 4h
- **content:** 辨識訊號(自傷風險/精神症狀/受暴/成癮)· 轉介流程與話術演練 · 界線:不做治療師,但需要治療師的基本功
- **note to agent:** 此週材料需經專業審閱,見 §8

### W25 · 諮商技巧移植
- **nodes:** `PRA` · **load:** 4h
- **content:** 主動傾聽/開放式提問/反映式回應 · 壞消息三段式傳達 · 來訪者否認整副牌時怎麼辦

### W26 · 講師個案示範
- **nodes:** `PRA` · **load:** 4h
- **content:** 三個完整真實個案含事後檢討 · **含一個講師自己解錯的公開拆解 —— 全課最重要的一小時**

### W27–28 · 學生個案督導
- **nodes:** `PRA` · **load:** 6h/wk
- **content:** 匿名個案報告 + 團體督導 · 每人至少上台兩次

### W29 · 執業與商業
- **nodes:** `PRA` · **load:** 4h
- **content:** 定價/時長/形式 · 回饋機制(追蹤問卷、三個月回訪)· 進修路徑

### W30 · 結業
- **load:** 5h
- **content:** 完整解讀評測(錄影,量表評分)· **重聽 W6 錄音** · 🔓 發還速查表,now a reference not a crutch

---

# PART 3 — SCAFFOLD REMOVAL SCHEDULE

Published to students in W1.

| Week | Action | Rationale |
|---|---|---|
| W1 | 🔓 發下完整 78 張速查表 | 安全感 |
| W8 | 🔒 收回小牌速查表,改發推導路徑卡 | `MIN` 已建立 |
| W11 | 🔒 收回大牌速查表 | `MAJ` 已建立 |
| W17 | 🔒 課堂練習禁用一切筆記 | `NAR` 要求即時整合 |
| W30 | 🔓 發還速查表作為參考書 | 工具而非拐杖 |

---

# PART 4 — READING LOG (graduation gate: 50 entries)

```
日期 / 問題 / 牌陣 / 抽到的牌 / 我的解讀 / 信心度 1–5
──────── 7–30 天後回填 ────────
實際發生 / 對在哪 / 錯在哪 / 錯誤類型
```

**Six error classes:** 過度樂觀 · 投射自身 · 忽略牌陣脈絡 · 關鍵字硬套 · 問題設計失誤 · 資訊不足仍下判斷

**Beginner accommodation:** W1–6 只要求兩行,不要求回填。完整格式自 W7 啟用。

**⚠️ This mechanism is non-removable.** Without it, `DEC` and `TOL` degrade into higher-grade memorization. It is the only feedback loop in the design.

---

# PART 5 — ASSESSMENT

## 5.1 Graduation rubric

| 面向 | 1 | 3 | 5 |
|---|---|---|---|
| 圖像觀察 | 只念牌名 | 描述主要元素 | 抓到次要細節並用上 |
| 系統運用 | 背關鍵字 | 用單一系統 | 多系統整合並說明取捨 |
| 牌陣整合 | 逐張講 | 有連結 | 單一連貫敘事 |
| 語言精確 | 模糊萬用句 | 具體 | 具體且可驗證 |
| 倫理 | 越界 | 守線 | 主動處理脆弱訊號 |
| 主體性 | 命定式宣告 | 中性描述 | 交還來訪者選擇權 |

**Gate:** 平均 ≥ 3,倫理項 ≥ 4。

## 5.2 Level exit deliverables

| Level | Week | Deliverable |
|---|---|---|
| 1 | W6 | 真人三張牌解讀錄音 |
| 2 | W14 | 自設 6 張牌陣,真人解讀錄影 |
| 3 | W22 | 三版本解讀 + 取捨說明書 |
| 4 | W30 | 完整解讀評測錄影 + 50 篇日誌 |

---

# PART 6 — DELIVERY INFRASTRUCTURE

| Item | Spec |
|---|---|
| Cohort size | ≤ 40(批改品質上限) |
| Practice group | 4 人固定,全程不換 |
| Reading Lab | 每週直播 90 分,全程錄影 |
| Lab format W1–14 | 30' 講師示範 / 40' 小組練習巡場 / 20' 卡點答疑 |
| Lab format W15–30 | 30' 示範+即時被質疑 / 40' 學生上台講師介入 / 20' 錯誤模式歸納 |
| Load curve | W1–6: 2h · W7–14: 3–4h · W15–22: 4–5h · W23–30: 4–6h |

Front段 optimizes for safety. Back段 optimizes for pressure testing.

---

# PART 7 — NON-NEGOTIABLE CONTENT CLAUSES

**Historical honesty — must appear verbatim in intent:**
- 塔羅起源於 15 世紀義大利紙牌遊戲(tarocchi)
- 埃及起源說是 1781 年 Court de Gébelin 的發明,非史實
- 「愚人之旅」是 Eden Gray 於 1960 年代提出的敘事框架,非古代傳統
- 生命之樹與旬星對應是黃金黎明的建構,非塔羅本源

**Deliberately excluded — do not add:**
- 牌義速查表作為教學主體(W30 前不得作為主要教材)
- 靈擺、水晶、通靈(稀釋方法論嚴謹度)
- 「準確率」行銷話術(準確的定義是「有用」,不是「命中」)
- 任何預測能力承諾(招生頁須明寫)

---

# PART 8 — OPEN DECISIONS (agent to resolve or escalate)

| # | Decision | Notes |
|---|---|---|
| 1 | W24 脆弱個案材料的專業審閱來源 | **Escalate to human.** 自傷/精神症狀辨識內容不應由 AI 單獨定稿 |
| 2 | 零占星基礎學生是否需要 W9 前的占星前導模組 | `AST` drip 是否足夠支撐 W21,尚未驗證 |
| 3 | 每週影片長度目標 | 未指定。建議 6–8 支 × 8–12 分 |
| 4 | 40 人 × 30 週的批改人力配置 | 現行設計的批改負荷未估算 |
| 5 | 希伯來字母與占星術語的中文譯名統一表 | 需建立 glossary |
| 6 | W18 `ICO` 與 W20 `PTH` 的保留與否 | 兩者 fan-out 均為 0。若壓縮,先砍 `PTH` |
| 7 | Marseille / Thoth 對照段落的深度 | 目前僅列為對照,未定義份量 |
| 8 | 定價與招生篩選機制 | 未涵蓋 |

---

# PART 9 — ATTRITION RISK REGISTER

| Week | Symptom | Countermeasure | Owner |
|---|---|---|---|
| W3–4 | 「好像沒學到什麼」 | W5 立即完整解讀製造成就感 | content |
| W8 | 收速查表焦慮 | 事前預告 + 推導路徑卡 | ops |
| W11 | 第二次收表 | 同上,強調已具備推導力 | ops |
| W15–16 | 宮廷牌撞牆 | 判定樹工具 + **回補 `ELE`** | content |
| W20 | 希伯來字母聽不懂 | 宣布不列入評量 | content |
| W23+ | 疲乏 | 停止新理論,全轉實戰 | design |

---

*End of handoff package. Dependency graph in §1 is the authoritative structure. Everything else is editable.*
