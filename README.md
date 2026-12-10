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

---

###  核心設計巧思（從使用者視角出發）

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


