# 📊 香港強積金表現及組合分析 | HK MPF Performance & Portfolio Analyzer

[![Streamlit App](https://streamlit.io)](https://streamlit.app)
![Python](https://shields.io)
![Zero AI Latency](https://shields.io)

> **[繁體中文說明](#繁體中文說明) | [English Documentation](#english-documentation)**

---

## 繁體中文說明

### 💡 專案緣起與設計初心

在香港，強積金（MPF）幾乎是每位打工仔最大的長線退休資產之一。然而，在日常觀察與親身管理強積金的過程中，我發現了幾個普遍卻常被忽略的痛點：

1. **資訊高度分散，缺乏一站式整合工具**：受託人、成分基金開支比率（FER）與過往回報數據散落在積金局網站與各受託人的基金便覽中，一般人很難直觀對比「自己手頭上的基金在全港處於什麼水平」。
2. **「被動接受」與缺乏諮詢途徑**：大多數人的強積金計劃都是入職時由公司代為選好，平時極少有人會特地預約強積金中介人諮詢，導致許多人長年持有高收費基金而不自知，也缺乏簡單易懂的門檻去理解運作規則。
3. **複利損耗難以直觀感受**：管理費相差 0.8% 或 1%，短期看似微不足道，但在 20 至 30 年的複利滾存下，足以蠶食數十萬港元退休金。

這個專案最初是為了**方便我自己評估宏利（Manulife）及其他受託人基金、規劃資產配置**而開發；後來看到身邊許多朋友與同事同樣對 MPF 一知半解，便決定將它打造成一個**集「數據查詢、複利試算、組合重整、實戰科普」於一體的免費開源網頁工具**，讓大家在手機或電腦上都能一秒看清自己的強積金狀況。

---

### ✨ 核心設計巧思（從使用者視角出發）

* **零 AI 延遲、100% 確定性金融運算**：摒棄耗時且可能產生幻覺的生成式 AI 依賴，全部採用 `NumPy-Financial` 與 `Pandas` 進行毫秒級精準複利與加權計算，確保每一次拉動滑桿都即時響應。
* **從「年齡」出發的直覺互動**：使用者無需自行心算距離 65 歲法定提取年齡還有多少年，只需輸入「目前年齡」，系統自動換算剩餘複利滾存期。
* **雙模式科學對比（隔離收費 vs 驗證經理人表現）**：
  * **模式 A（同市場假設）**：鎖定相同的扣費前市場回報，純粹隔離出不同受託人管理費（FER）對長線資產的確定性蠶食。
  * **模式 B（過往 5 年實際年率化回報）**：直接套用積金局官方歷年回報計算的幾何平均年率化淨回報（CAGR），客觀檢驗主動型基金的高收費是否真正轉化為跑贏同業的表現。
* **貼合香港受託人 App 的「基金轉換」操作邏輯**：在組合重整計算器中，除了算出買賣差額，更自動換算「轉出該基金百分比（%）」並支援一鍵匯出 CSV 清單，方便用戶打開受託人 App 執行基金轉換時直接對照填寫。
* **情境式微科普與實戰百科**：針對行業術語（如 `FER`、`DIS`、`半自由行`、`eMPF 積金易`）提供行內提示氣泡與獨立圖文百科分頁，降低理財門檻。

---

### 🚀 五大核心功能模組

1. **⚔️ 單隻基金開支與表現對比**：
   * 內置全港 **11 間受託人、446 隻註冊成分基金**官方最新數據（支援隨時上傳積金局 `Fund_Information_Table_result.xlsx` 自動解析更新）。
   * 支援對比「同類最低開支基金」、「香港 DIS 法定收費上限（0.95%）」及「自選指定基金（優先置頂同受託人內部基金）」。
   * 自動拆解最終預計結餘中的「累計投入純本金」與「預計複利總收益」。
2. **🎯 同類基金回報與開支四象限散點圖**：
   * 將同一資產類別下的全港基金繪製於「5年年率化回報 vs 基金開支比率 (FER)」四象限座標圖上，並高亮標記用戶當前持有的基金，一眼辨識低開支高回報的競爭力基金與高收費落後基金。
3. **⚖️ 強積金組合一鍵重整 (Rebalance) 計算器**：
   * 自由多選受託人旗下成分基金，提供「進取型 / 均衡型 / 穩健型」一鍵參考配置範本。
   * 自動計算組合「加權平均 FER」，生成具體「建議轉入 / 建議轉出」金額與受託人 App 操作百分比參考，支援一鍵下載 CSV 指示表。
4. **📊 各受託人客觀數據概覽**：
   * 支援按「股票基金 / 混合資產基金 / 債券及貨幣市場基金」分組統計全港 11 間受託人的平均開支比率與平均 5 年年率化回報，避免跨類別比較失真。
5. **📖 MPF 實戰百科與操作指南**：
   * 以卡片式互動介面整合積金局公開指引，涵蓋 FER 扣費原理、DIS 自動降風險機制、僱員自選安排（半自由行）、積金易（eMPF）個人帳戶整合及 TVC 扣稅上限速查。

---

### 🛠️ 技術架構與本地運行

* **前端與視覺化**：`Streamlit` + `Plotly`（自訂響應式 CSS 卡片懸停動畫與立體半框頁籤）
* **金融與數據處理**：`Pandas` + `NumPy` + `NumPy-Financial` + `OpenPyXL`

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

## English Documentation

### 💡 Motivation & Product Vision

In Hong Kong, the Mandatory Provident Fund (MPF) represents one of the largest long-term retirement assets for the working population. However, through personal experience managing MPF accounts and observing peers, several structural pain points stood out:

1. **Fragmented Information**: Fund Expense Ratios (FER), trustee schemes, and historical performance data are scattered across official platforms and individual fund fact sheets, making cross-trustee comparisons difficult for everyday employees.
2. **Passive Participation & Lack of Accessible Guidance**: Most employees simply accept the default scheme arranged by their employers and rarely consult licensed MPF intermediaries. Many remain unaware of high management fees eroding their returns or lack a beginner-friendly entry point to understand MPF mechanics.
3. **Underestimated Compounding Fee Drag**: A 0.8%–1.0% difference in annual management fees seems negligible in a single year, yet over a 20- to 30-year horizon, compounding fee drag can cost hundreds of thousands of Hong Kong dollars.

Originally built as a personal tool to evaluate **Manulife** and peer trustee funds, this project evolved into an **all-in-one, open-source MPF analytics and educational web app** designed to empower everyday users with transparent data, instant compounding simulations, and actionable portfolio rebalancing.

---

### ✨ Key Design Principles (User-Centric UX)

* **Zero AI Latency, 100% Deterministic Financial Math**: Built entirely on `NumPy-Financial` and `Pandas` rather than generative AI, guaranteeing millisecond-level calculation precision and instant slider responsiveness without hallucinations.
* **Age-Driven Horizon Modeling**: Users simply input their **Current Age**, and the engine automatically calculates the remaining compounding horizon until the statutory MPF withdrawal age of **65**.
* **Dual-Mode Scientific Comparison**:
  * **Mode A (Same-Market Assumption)**: Locks gross market return across both funds to isolate the pure, deterministic impact of FER differences over time.
  * **Mode B (5-Year Actual Annualized Return)**: Uses geometric mean annualized returns (CAGR) derived from official MPFA calendar-year figures to test whether an active manager's performance justifies higher fees.
* **Actionable Switching Export**: Calculates exact rebalancing amounts alongside **percentage-to-switch figures (%)** tailored to trustee mobile apps (e.g., Manulife App), complete with one-click UTF-8 CSV export.
* **Contextual Micro-Education**: Integrates inline tooltips (`help`) and a dedicated 8-card MPF knowledge hub explaining `FER`, `DIS`, `Employee Choice Arrangement (ECA)`, and `eMPF` consolidation in plain language.

---

### 🚀 Five Core Modules

1. **⚔️ Single-Fund Fee & Performance Comparison**: Covers **446 registered constituent funds across all 11 HK trustees** (with built-in smart parser supporting direct uploads of official MPFA `Fund_Information_Table_result.xlsx` files). Breaks down projected balances into **Total Principal Contributed** vs. **Projected Compounding Returns**.
2. **🎯 Four-Quadrant Peer Scatter Plot**: Visualizes all funds within the same asset class by *5-Year Annualized Return vs. FER (%)*, highlighting the user's selected fund against market averages.
3. **⚖️ One-Click Portfolio Rebalance Calculator**: Multi-select funds under a trustee, apply one-click strategy presets (*Aggressive / Balanced / Conservative*), compute **Weighted Average FER**, and export switching instructions.
4. **📊 Objective Trustee Statistical Overview**: Aggregates average FER and 5-year annualized returns across all 11 trustees, segmented by asset class (*Equity / Mixed Assets / Bond & Money Market*) to ensure fair apples-to-apples comparisons.
5. **📖 MPF Practical Encyclopedia**: Interactive card-based guide summarizing MPFA rules on fee structures, DIS de-risking, ECA semi-portability, eMPF account consolidation, and TVC tax deductions.

---

### 🛠️ Tech Stack & Quick Start

* **UI & Visualization**: `Streamlit` + `Plotly` (Custom CSS folder-style tabs and interactive hover cards)
* **Financial & Data Engine**: `Pandas`, `NumPy`, `NumPy-Financial`, `OpenPyXL`

```bash
git clone https://github.com
cd hk-mpf-analyzer
pip install -r requirements.txt
streamlit run app.py
```

---

### ⚖️ Disclaimer / 免責聲明

This application is developed solely for personal data analysis, financial simulation, and educational purposes based on publicly available data from the Mandatory Provident Fund Schemes Authority (MPFA). It does not constitute any offer, solicitation, or regulated investment advice regarding any MPF scheme or constituent fund. Past performance is not indicative of future results.
