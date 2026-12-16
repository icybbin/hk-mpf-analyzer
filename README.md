# HK MPF Performance & Portfolio Analyzer
link: [https://hk-mpf-analyzer.streamlit.app/]

> **[English version](#English) | [繁中版本](#繁中版本)**  

---

## English version

###  Motivation & Product Vision

In Hong Kong, the Mandatory Provident Fund (MPF) is one of the largest long-term retirement assets for the working population. However, through personal experience managing MPF accounts and observing friends and colleagues, several structural pain points became apparent:

1. **Fragmented Data & Lack of Unified Tools**: Fund Expense Ratios (FER), trustee schemes, and historical return figures are scattered across official platforms and individual fund fact sheets, making cross-trustee comparisons difficult for everyday employees.
2. **Passive Participation & Limited Access to Guidance**: Most employees simply accept the default MPF scheme arranged by their employers upon onboarding and rarely consult licensed MPF intermediaries. Many remain unaware of high management fees silently eroding their retirement savings or lack a beginner-friendly entry point to understand MPF mechanics.
3. **Underestimated Compounding Fee Drag**: A 0.8%–1.0% difference in annual management fees looks negligible in a single year, yet over a 20- to 30-year compounding horizon, fee drag can cost hundreds of thousands of Hong Kong dollars.

Originally built as a personal tool to evaluate **Manulife** and peer trustee funds, this project evolved into an **all-in-one, open-source MPF analytics, portfolio rebalancing, market temperature, and educational web application** designed to empower everyday users with transparent data and actionable insights.

---

###  Key Design Principles (User-Centric UX)

* **Zero AI Latency, 100% Deterministic Financial Math**: Built entirely on `NumPy-Financial` and `Pandas` rather than generative AI, guaranteeing millisecond-level calculation precision, zero hallucinations, and instant slider responsiveness.
**Streamlined 5-Tab Decision Flow**: Structured around real user decision-making habits—moving logically from **Individual & Multi-Fund Compounding Analysis** ➔ **Portfolio Rebalancing** ➔ **Live Market Conditions** ➔ **Trustee-Wide Data & Quadrant Insights** ➔ **MPF Practical Guide**.
* **Age-Driven Horizon Modeling**: Users simply input their **Current Age**, and the engine automatically calculates the remaining compounding horizon until the statutory MPF withdrawal age of **65**.
* **Persistent Context & Beginner Onboarding**: Features a prominent top summary banner displaying active simulation parameters alongside highlighted sidebar toggle cues (`>>`) so first-time and mobile users never miss the input controls.
* **Dual-Mode Scientific Comparison**:
  * **Mode A (Same-Market Assumption)**: Locks gross market return across both funds (auto-calibrated by asset class: 7.5% Equity, 5.5% Mixed Assets, 2.5% Bond/Conservative) to isolate the pure, deterministic impact of FER differences.
  * **Mode B (5-Year Actual Annualized Return)**: Uses geometric mean annualized returns (CAGR) derived from official MPFA calendar-year figures (net of fees, preventing double-deduction) to test whether an active manager's performance justifies higher fees.
* **Actionable Switching Export**: Calculates exact rebalancing amounts alongside **percentage-to-switch figures (%)** tailored to trustee mobile apps (e.g., Manulife App), complete with one-click UTF-8 CSV export.
* **Dual-Theme & Mobile-First Responsive UI**: Dynamically adapts to both Light and Dark modes using native CSS theme variables, featuring folder-style tabs, interactive hover-glow cards, and compact mobile media queries (`@media max-width: 768px`).

---

###  Five Core Modules

1. **Single-Fund & Cross-Trustee Multi-Fund Comparison (`1. 我的基金與同類對比`)**:
   * Pre-loaded with **446 registered constituent funds across all 11 Hong Kong trustees** (with a built-in smart Excel/CSV parser supporting direct uploads of official MPFA `Fund_Information_Table_result.xlsx` files).
   * Compare your current fund 1-on-1 against the **Category Lowest-FER Fund**, the **DIS Statutory Fee Cap (0.95%)**, or **Any Custom Fund** (prioritizing funds within your current trustee for intra-scheme switching analysis), with transparent breakdowns of **Total Principal Contributed** vs. **Projected Compounding Returns**.
   * Includes an integrated **Cross-Trustee Multi-Fund Compounding PK** section allowing side-by-side multi-line trajectory and parameter comparison for up to **5 funds** simultaneously.
2. **One-Click Portfolio Rebalance Calculator (`2. 強積金組合一鍵重整`)**:
   * Multi-select constituent funds under a trustee, apply one-click allocation presets (*Aggressive 80/20*, *Balanced 60/40*, *Conservative 30/70*), and compute the **Portfolio Weighted Average FER**.
   * Generates exact **Switch-In / Switch-Out** amounts and **Trustee App Switching Percentages (%)**, exportable as a UTF-8 CSV checklist.
3. **Live Market Thermometer & Discipline Reminders (`3. 實時環球市場概況`)**:
   * Integrates `yfinance` (cached hourly) to track **Global Equities (`ACWI`)**, **US Equities (`^GSPC`)**, **HK Equities (`^HSI`)**, and **Market Volatility (`^VIX`)**.
   * Visualizes **52-Week Range Position (%)** via semi-circular gauge charts alongside **200-Day Moving Average** trend lines and rule-based discipline reminders tailored to the user's remaining years to retirement (strictly non-advisory).
4. **Trustee Statistical Overview & Four-Quadrant Scatter Plot (`4. 各受託人數據與透視`)**:
   * Displays a full-height, zero-truncation summary table and horizontal bar charts comparing average FER, minimum FER, and 5-year annualized returns across all 11 trustees, segmented by asset class (*Equity / Mixed Assets / Bond & Money Market*).
   * Combines the **Four-Quadrant Peer Scatter Plot** (*5-Year Annualized Return % vs. FER %*) to visualize where your selected fund stands relative to all peer funds in the same category.
5. **MPF Practical Encyclopedia (`5. MPF 指引與操作指南`)**:
   * An 8-card interactive guide summarizing MPFA rules on FER deductions, DIS automatic de-risking, Risk Levels (1–7), Employee Choice Arrangement (ECA semi-portability), **eMPF** account consolidation, rebalancing timing, and TVC tax deduction limits.


---

###  Tech Stack & Local Setup

* **Frontend & Visualization**: `Streamlit` + `Plotly` (Custom responsive CSS folder tabs, gauge indicators, and hover-glow cards)
* **Financial & Data Engine**: `Pandas`, `NumPy`, `NumPy-Financial`, `OpenPyXL`, `yfinance`

```bash
# 1. Clone the repository
git clone https://github.com
cd hk-mpf-analyzer

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the application locally
streamlit run app.py
```

---

## 繁中版本

# 香港強積金表現與投資組合分析工具

###  專案緣起與設計初心

在香港，強積金（MPF）幾乎是每位打工仔最大的長線退休資產之一。然而，在日常觀察與親身管理強積金的過程中，我發現了幾個普遍卻常被忽略的痛點：

1. **資訊高度分散，缺乏一站式整合工具**：受託人、成分基金開支比率（FER）與過往回報數據散落在積金局網站與各受託人的基金便覽中，一般人很難直觀對比「自己手頭上的基金在全港處於什麼水平」。
2. **「被動接受」與缺乏諮詢途徑**：大多數人的強積金計劃都是入職時由公司代為選好，平時極少有人會特地預約強積金中介人諮詢，導致許多人長年持有高收費基金而不自知，也缺乏簡單易懂的門檻去理解運作規則。
3. **複利損耗難以直觀感受**：管理費相差0.8%或1%，短期看似微不足道，但在20至30年的複利滾存下，甚至足以蠶食數十萬港元退休金。

這個專案最初是為了**方便我自己評估目前公司選擇的宏利MPF計劃，及其他受託人基金、規劃資產配置**而開發；後來看到身邊許多朋友與同事同樣對MPF一知半解，便決定將它打造成一個**集「數據查詢、複利試算、組合重整、市場溫度、實際科普」於一體的免費開源網頁工具**，能夠讓大家在手機或電腦上都能一秒看清自己的強積金狀況。

由於初版朋友試用後反映内容太專業，對於完全不懂強積金的小白來説有一定的閲讀難度。因此新增入門版做科普入口，預設開啟；專業版原有五大分頁、側邊欄與試算邏輯完整保留，可在頁面頂部以「入門版／專業版」切換。入門版全部使用書面語，保證不懂廣東話也看得懂；內容只作教育說明，試算為假設情境，不保證回報，亦不構成投資建議，不推薦買入任何特定基金。

---

## 入門版

版面以 01–05 章節編號與分隔線劃分，互動區（導覽、收費計算器、檢查清單）以帶框卡片容器包住，與白底科普文字交替，手機上一眼分清操作區與閱讀區。

###  核心設計巧思

* **先教育、後分析**：朋友反饋專業版「太專業、看不明白」，入門版不刪減專業功能，而是把入口改成引導式體驗——先用 3 分鐘搞清楚「錢去了哪裏」，再進入數據分析，降低新手第一步的門檻。
* **從認知到行動的漏斗**：章節按「自身狀況估算 → 運作原理 → 名詞通俗說明 → 費用複利試算 → 自查清單 → 破除迷思 → 前往專業版」遞進，不一開始就丟複雜圖表嚇跑用戶。
* **去術語化文案**：把「組合重整」說成「把不同基金的比例調整回你希望的分配」，把「年率化回報」說成「攤分為平均每年大約賺多少，不代表每年都一樣」；全頁書面語，不懂廣東話也看得懂。
* **不預選的誠實互動**：第 3、4 題不預設「知道」，未選不彈回饋，避免替用戶假設答案；選了才給針對性下一步，讓問答有真實互動感。
* **依年齡動態預設結餘**：預設結餘隨年齡與供款估算，57 歲不會只帶出 HK$30,000；距離退休較短時主動提醒複利時間短、差距看似較小，避免新手誤判「收費不重要」。
* **區塊連動明示**：收費試算上方寫明「依你上方設定計算」，讓用戶明白數字來源，也理解年齡愈輕、複利差距愈大。
* **邊界不反邏輯**：收費低於 0.6% 基準時綠框跟隨較低一方，提示改為「已低於基準」；月薪為 0、自僱勾選等邊界情況都有對應文案與公式，邏輯沒有死角。
* **手機優先的防誤觸**：圖表鎖定座標軸、隱藏工具列，滑動頁面碰到圖表不會誤觸縮放；參考型內容收進 tabs、FAQ 用摺疊選單，縮短滑動距離。
* **數據帶入不重填**：入門版填好的年齡、供款、結餘一鍵帶入專業版側邊欄，轉化不斷點；檢查清單進度達標後以綠色提示推一把。
* **合規與預期管理**：開頭區分「強積金不是銀行存款」，試算誠實標明假設（扣除費用前年回報 5.5%），全程提示不保證賺錢、不構成投資建議；香港法規細節（供款上下限、DIS 0.95% 上限、積金易、半自由行）準確帶出，方便新手核對糧單與帳戶。

---

###  核心功能

1. **3 分鐘新手導覽**：
第 1 題年齡滑桿、第 2 題月薪輸入，即時估算距離 65 歲年期與每月合共供款（僱員 5%＋僱主 5%），並提示月薪 HK$30,000 或以上合共供款上限 HK$3,000、月薪低於 HK$7,100 僱員可免供款。
月薪下方設自僱人士勾選框：勾選後每月供款改按入息 5% 計算，月入 HK$30,000 或以上上限 HK$1,500，低於 HK$7,100 可免供款；03 試算與前往專業版帶入的供款同步套用。
月薪輸入 0（無業／待業）時，提示框自動切換文案，說明無須強制供款，但過往個人帳戶仍繼續投資滾存並扣除費用；03 只要有結餘，圖表仍可運算。
第 3 題「知道自己使用哪一家受託人嗎」與第 4 題「知道自己選擇了什麼基金嗎」不預選，未選不顯示回饋；每個選項均有針對性動態回饋：不知道／不肯定受託人會提示下載「積金易 eMPF」或翻查入職文件／周年權益報表；不知道基金會說明如何查看組合及可能已按預設投資策略（DIS）投資；使用預設安排會說明 DIS 特性與 0.95% 收費上限；選「知道」亦有確認與下一步引導。

2. **強積金運作原理**：
以流程說明：供款 5%＋僱主 5% → 進入強積金帳戶 → 買入基金 → 投資股票／債券 → 帳戶價值隨市場升跌 → 65 歲後提取；並提醒強積金不是銀行存款、不保證賺錢、短期下跌不代表要立即轉換基金。
「常見基金種類」與「核心投資名詞」以 tabs 並排切換，縮短手機滑動距離：前者通俗說明股票／混合資產／債券／保守基金與 DIS 買了什麼，後者解釋基金開支比率（FER）、年率化回報、組合重整等名詞。

3. **為什麼收費這麼重要**：
收費計算器連動 01 的年齡、距離 65 歲年數、每月供款，並在試算上方明示連動設定；目前結餘預設按年齡與供款粗略估算（如 30 歲約 HK$130,000），用戶手動修改後不會被年齡調整覆蓋。距離退休少於 15 年時另加說明，差距較小是因複利時間較短，不代表收費不重要。
試算假設扣除費用前年回報 5.5%，比較用戶輸入收費與 0.6% 低收費基準：手機並排對比卡（低收費一方綠框）加下方醒目色塊顯示長遠相差金額，並以雙線圖呈現預計結餘隨年數走勢。
邊界處理：收費滑桿低於 0.6% 時綠框改到用戶一方，提示「已低於基準，長遠預計多 HK$…」；等於 0.6% 時兩邊同為綠框並提示金額相同；不出現負數或 HK$0。圖表鎖定座標軸並隱藏工具列，手機滑動不會誤觸縮放，標題不被遮擋。

4. **新手檢查清單**：
7 項可勾選清單，涵蓋查閱受託人與基金（積金易應用程式／周年權益報表）、結餘、收費、風險水平、整合個人帳戶等。
勾選即時顯示進度條與「已完成 X／7 項準備」；達 4／7 項起改為綠色提示，鼓勵進入專業版對比基金表現與收費；全部完成另有完成提示。

5. **新手常見誤解**：
10 條摺疊 FAQ，核心 4 題排最前：下跌是否立即轉保守基金、收費 1% 的影響、轉工後舊帳戶整合、怎樣判斷組合風險是否合理（以 DIS 配置邏輯為客觀基準）。
其餘涵蓋過去回報最高是否最好、公司已選好是否不用理、年輕人是否全買股票、半自由行、提取年齡（一般 65 歲，60 歲提早退休／永久離港等法定情況除外）。
合併一條「無業、自僱人士或想額外儲蓄（TVC），強積金應該怎樣處理？」，以三點說明無業／轉工空窗期、自僱 5% 供款上下限、TVC 提取限制與每年 HK$60,000 扣稅額（與合資格延期年金共用上限）及一般自願性供款（VC）的提取彈性。

6. **與專業版的銜接**：
頁面底部單一行動呼籲「前往專業版分析我的基金」，點擊後自動捲動至專業版頂部，並經 session state 帶入入門版填寫的年齡、每月供款與結餘到專業版側邊欄，不用重填，側邊欄會顯示已帶入提示。
全站隱藏 Fork／GitHub 等開發者工具列；專業版手機側邊欄展開按鈕為灰框透明底，下滑隱藏、上滑出現。專業版全部圖表同樣鎖定座標軸並隱藏工具列，避免滑動誤觸。


---

## 專業版

###  核心設計巧思

* **零 AI 延遲、100% 確定性金融運算**：摒棄耗時且可能產生幻覺的生成式 AI 依賴，全部採用 `NumPy-Financial` 與 `Pandas` 進行毫秒級精準複利與加權計算，確保每一次拉動滑桿都即時響應。
* **貼合決策動線的五大精簡分頁**：按香港打工仔真實的思考順序編排——由**個人及多基金時間複利對比** ➔ **現有組合比例重整** ➔ **實時環球市場冷暖參考** ➔ **全港受託人數據與四象限透視** ➔ **MPF 實戰指引百科**，邏輯連貫、零功能重疊。
* **從「年齡」出發的直覺互動**：使用者無需自行心算距離 65 歲法定提取年齡還有多少年，只需輸入「目前年齡」，系統自動換算剩餘複利滾存期。
* **跨分頁持續參照與新手引導**：針對手機端側邊欄預設收起容易被忽略的痛點，在正文頂部加入醒目的「當前試算條件狀態條」並標亮左上角 `>>` 展開按鈕，讓新手第一眼就知道如何輸入個人資料，切換分頁時亦能隨時核對設定。
* **雙模式科學對比（隔離收費 vs 驗證基金經理表現）**：
  * **模式 A（同市場假設）**：根據所選基金類別自動預設合理的扣費前市場回報（股票 7.5%、混合資產 5.5%、債券/保守 2.5%），純粹隔離出不同受託人管理費（FER）對長線資產的確定性蠶食。
  * **模式 B（過往 5 年實際年率化回報）**：直接套用積金局官方歷年回報計算的幾何平均年率化淨回報（CAGR，已扣除各自管理費且絕不重複扣減），客觀檢驗主動型基金的高收費是否真正轉化為跑贏同業的表現。
* **貼合香港受託人 App 的「基金轉換」操作邏輯**：在組合重整計算器中，除了算出買賣差額，更自動換算「轉出該基金百分比（%）」並支援一鍵匯出 UTF-8 CSV 清單，方便用戶打開受託人 App 執行基金轉換時直接對照填寫。
* **雙主題與手機端響應式適配**：全面採用 Streamlit 原生主題變數，完美適配明亮模式（Light Mode）與深色模式（Dark Mode），並透過 `@media (max-width: 768px)` 針對手機螢幕優化標題留白與字體比例。

---

###  五大核心功能模組

1. **我的基金與同類對比（含跨受託人多基金同台 PK）(`1. 我的基金與同類對比`)**：
   * 內置全港 **11 間受託人、446 隻註冊成分基金**官方最新數據（支援隨時上傳積金局 `Fund_Information_Table_result.xlsx` 自動跳過標題行並計算 5 年複利年率化回報）。
   * 支援 1 對 1 對比「同類最低開支基金」、「香港 DIS 法定收費上限（0.95%）」及「自選指定基金（自動置頂當前受託人內部基金，方便模擬在職期間內部轉換）」，並附帶白話算式速讀條拆解「累計投入純本金」與「預計複利總收益」。
   * 頁面下方整合**跨受託人多基金同台複利對比**，可同時勾選全港任意最多 **5 隻**不同受託人基金，並排對比複利走勢曲線與核心參數。
2. **強積金組合一鍵重整 (Rebalance) 計算器 (`2. 強積金組合一鍵重整`)**：
   * 自由多選受託人旗下成分基金，提供「進取型 / 均衡型 / 穩健型」一鍵參考配置範本。
   * 自動計算組合「加權平均 FER」，生成具體「建議轉入 / 建議轉出」金額與受託人 App 操作百分比參考，支援一鍵匯出 CSV 指示表。
3. **實時環球市場概況與紀律提示 (`3. 實時環球市場概況`)**：
   * 透過 `yfinance`（每小時自動快取）追蹤**環球股市 (`ACWI`)**、**美股 (`^GSPC`)**、**港股 (`^HSI`)**及**環球波幅 (`^VIX`)**。
   * 以半圓形冷暖儀表盤直觀展示各市場的 **52 週區間位置 (%)**，配合 **200 天移動平均線**走勢圖及結合用戶距離 65 歲退休年期的客觀紀律提示（明文公開計算公式與基準局限性，絕不發短線交易訊號）。
4. **各受託人數據統計與四象限透視 (`4. 各受託人數據與透視`)**：
   * 完整展開全港 11 間受託人的平均開支比率、最低開支比率與平均 5 年年率化回報統計表及長條圖，支援按「股票基金 / 混合資產基金 / 債券及貨幣市場基金」分組篩選，避免跨類別比較失真。
   * 整合**全港主流受託人基金「回報 vs 開支」四象限散點圖**，高亮標記用戶當前持有的基金，一眼看清其在同類市場中的性價比定位。
5. **MPF指引與操作指南 (`5. MPF 指引與操作指南`)**：
   * 以 8 張互動懸停卡片整合積金局公開指引，涵蓋 FER 扣費原理、DIS 自動降風險機制、風險級別（1–7 級）解讀、僱員自選安排（半自由行）、**積金易 (eMPF)** 個人帳戶整合、組合重整時機及 TVC 扣稅上限速查。


---

###  技術架構與本地運行

* **前端與視覺化**：`Streamlit` + `Plotly`（自訂響應式 CSS 立體半框頁籤、半圓儀表盤及懸停發光卡片）
* **金融與數據處理**：`Pandas`、`NumPy`、`NumPy-Financial`、`OpenPyXL`、`yfinance`

```bash
# 1. 複製倉庫
git clone https://github.com
cd hk-mpf-analyzer

# 2. 安裝依賴套件
pip install -r requirements.txt

# 3. 啟動本地網頁
streamlit run app.py
```

---

###  Disclaimer / 免責聲明

This application is developed solely for personal data analysis, financial simulation, and educational purposes based on publicly available data from the Mandatory Provident Fund Schemes Authority (MPFA). It does not constitute any offer, solicitation, or regulated investment advice regarding any MPF scheme or constituent fund. Past performance is not indicative of future results.


---


### 視覺界面
1. 主頁面（1）：含左側信息錄入+第一部分 我的基金與同類對比
<img width="853" height="427" alt="image" src="https://github.com/user-attachments/assets/4d59843e-feb3-4bb3-a889-3280eaa2568d" />

2. 主頁面（2）：含跨受託人多基金同台複利對比
<img width="865" height="425" alt="image" src="https://github.com/user-attachments/assets/683065a8-11f8-44e6-8452-23d2e030005b" />

3. 第二部分 強積金組合一鍵重整計算器
 <img width="856" height="423" alt="image" src="https://github.com/user-attachments/assets/2692c77e-c2e4-4629-b9b1-ad5db0409687" />
 
4. 第三部分 實時環球市場概況與紀律提示（1）
<img width="856" height="428" alt="image" src="https://github.com/user-attachments/assets/5ed25705-4209-4bcd-9d44-a9948dc675d8" />

5. 第三部分 實時環球市場概況與紀律提示（2）
<img width="865" height="419" alt="image" src="https://github.com/user-attachments/assets/d1679bfd-03e1-4623-b35a-0e6e71125cca" />

6. 第四部分 全港強積金受託人客觀開支及回報統計（1）
<img width="855" height="420" alt="image" src="https://github.com/user-attachments/assets/f337640a-f5f2-4927-a18e-bd83d26dd45d" />

6. 第四部分 四象限透視（2）
<img width="856" height="406" alt="image" src="https://github.com/user-attachments/assets/4402b815-8cf0-4967-89ca-a54fe516295a" />

7. 第五部分 強積金表現及組合分析工具
<img width="856" height="428" alt="image" src="https://github.com/user-attachments/assets/4881e63e-2adc-48c7-b0b5-4ae497338cfc" />


