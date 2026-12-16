# HK MPF Performance & Portfolio Analyzer
link: [https://hk-mpf-analyzer.streamlit.app/]

> **[English version](#English) | [繁中版本](#繁中版本)**  

---

## English version

###  Motivation & Product Vision

In Hong Kong, the Mandatory Provident Fund (MPF) is one of the largest long-term retirement assets for most working people. Yet through day-to-day observation and managing my own MPF account, I noticed several common but easily overlooked pain points:

1. **Highly fragmented information, with no one-stop integrated tool**: Trustees, constituent fund expense ratios (FER), and past-return data are scattered across the MPFA website and individual trustees' fund fact sheets, making it hard for ordinary people to see at a glance where their own fund stands across Hong Kong.
2. **Passive acceptance and few routes to advice**: Most people's MPF schemes are chosen for them by their employer on joining, and very few ever book an MPF intermediary for advice. As a result, many people hold high-fee funds for years without knowing it, and lack a simple, understandable entry point for learning how the system works.
3. **Compounding fee drag is hard to feel intuitively**: A management-fee difference of 0.8% or 1% looks negligible in the short term, but compounded over 20 to 30 years it can erode hundreds of thousands of Hong Kong dollars of retirement savings.

This project was originally built **to help me evaluate the Manulife MPF scheme chosen by my current employer, along with other trustees' funds, and to plan my asset allocation**. Later, seeing that many friends and colleagues likewise knew little about MPF, I decided to turn it into a **free, open-source web tool combining data lookup, compounding simulations, portfolio rebalancing, market temperature, and practical education**, so anyone can see their MPF position clearly in seconds, on mobile or desktop.

***Update***: Friends who tried the first version said it was too technical, and people who know nothing about MPF would find it hard to read. A beginner mode was therefore added as an educational entry point and opens by default; the professional mode's original five tabs, sidebar, and calculation logic are fully retained, switchable at the top of the page via "入門版／專業版" (Beginner / Professional). Beginner content is written entirely in written Chinese, readable without Cantonese; it is educational only, simulations are hypothetical scenarios, returns are not guaranteed, it does not constitute investment advice, and it never recommends buying any specific fund.

---

## Beginner Mode

The page is organised into numbered sections 01–05 separated by dividers. Interactive areas (guide, fee calculator, checklist) sit inside bordered card containers alternating with plain educational text, so on mobile the action areas and reading areas are easy to tell apart at a glance.

###  Key Design Principles

* **Educate first, analyse second**: Friends said professional mode was "too technical to understand", so beginner mode does not cut professional features; instead it turns the entry point into a guided experience — three minutes to understand where the money goes, then data analysis — lowering the first-step barrier for newcomers.
* **Awareness-to-action funnel**: Sections progress through "personal situation estimate → how MPF works → plain-language terms → fee compounding simulation → self-check list → misconceptions → professional mode", instead of opening with complex charts that scare users off.
* **De-jargonised copy**: "Portfolio rebalancing" is explained as "adjusting the proportions of different funds back to the allocation you want", and "annualised return" as "spread out as roughly how much is earned per year on average, not that every year is the same"; the whole page uses written Chinese readable without Cantonese.
* **Honest, un-preselected interaction**: Questions 3 and 4 do not default to "I know" and show no feedback before answering, so the guide never assumes the user's answers; targeted next steps appear only after a choice, making the Q&A genuinely interactive.
* **Age-aware default balance**: The default balance scales with age and contributions, so a 57-year-old does not start from only HK$30,000; near retirement the page proactively reminds users that compounding time is short and the gap looks smaller, preventing the misreading that "fees don't matter".
* **Visible section linkage**: The fee simulation states above the results that it is calculated from the settings above, so users understand where the numbers come from and why a younger age means a larger compounding gap.
* **No illogical boundaries**: Below the 0.6% benchmark the green frame follows the lower fee and the prompt changes to "already below benchmark"; edge cases such as zero salary and the self-employed checkbox each have matching copy and formulas, leaving no logical dead ends.
* **Mobile-first mis-tap protection**: Charts lock their axes and hide toolbars, so touching a chart while scrolling the page does not trigger zoom; reference content sits in tabs and FAQs in collapsible sections, shortening the scroll distance.
* **Data handover without re-typing**: Age, contribution, and balance entered in beginner mode carry into the professional sidebar in one tap, keeping conversion unbroken; the checklist turns green once past the halfway mark to give the next step a push.
* **Compliance and expectation-setting**: The opening distinguishes MPF from bank deposits, simulation assumptions (5.5% annual return before fees) are stated honestly, and the page reminds users throughout that returns are not guaranteed and this is not investment advice; Hong Kong regulatory details (contribution limits, the DIS 0.95% cap, eMPF, semi-portability) are given accurately so newcomers can check them against payslips and accounts.

---

###  Core Features

1. **3-Minute Newcomer Guide**:
Question 1 (age slider) and Question 2 (monthly salary input) instantly estimate the years remaining to age 65 and total monthly contributions (employee 5% + employer 5%), noting the HK$3,000 combined contribution cap at a salary of HK$30,000 or above and the employee exemption below HK$7,100.
A self-employed checkbox sits below the salary input: when ticked, monthly contributions switch to 5% of income, capped at HK$1,500 at a monthly income of HK$30,000 or above and exempt below HK$7,100; the Section 03 simulation and the contribution carried into professional mode update in sync.
Entering a salary of 0 (unemployed / between jobs) switches the guidance text automatically, explaining that no mandatory contributions are due but existing personal accounts keep investing, compounding, and incurring fund fees; Section 03 still runs as long as there is a balance.
Question 3 ("Do you know which trustee you use?") and Question 4 ("Do you know which fund you chose?") start unselected, with no feedback shown before answering; every option gives targeted, dynamic feedback: not knowing or being unsure of the trustee points to downloading the "積金易 eMPF" app or checking onboarding documents / the annual benefit statement; not knowing the fund explains how to check the portfolio and that it may already follow the Default Investment Strategy (DIS); using the default arrangement explains DIS features and its 0.95% fee cap; answering "I know" likewise gives confirmation plus a next step.

2. **How MPF Works**:
A flow explanation: your 5% contribution + employer 5% → into the MPF account → fund purchase → investment in stocks / bonds → account value moves with the market → withdrawal after age 65; with reminders that MPF is not a bank deposit, returns are not guaranteed, and a short-term fall does not mean switching funds immediately.
"Common Fund Types" and "Core Investment Terms" sit in side-by-side tabs to shorten mobile scrolling: the former explains in plain language what equity / mixed-asset / bond / conservative funds and DIS hold; the latter explains terms such as Fund Expense Ratio (FER), annualised return, and portfolio rebalancing.

3. **Why Fees Matter**:
The fee calculator is linked to the age, years to 65, and monthly contribution from Section 01, with the linked settings stated above the simulation; the current balance defaults to a rough estimate based on age and contributions (e.g. about HK$130,000 at age 30), and once edited manually it is not overwritten by age adjustments. Within 15 years of retirement, extra text explains that a smaller gap reflects shorter compounding time, not that fees stop mattering.
Assuming a 5.5% annual return before fees, it compares the user's fee input against a 0.6% low-fee benchmark: side-by-side mobile comparison cards (green frame on the lower-fee side), a highlighted block showing the long-term difference, and a two-line chart of projected balance over the years.
Boundary handling: when the fee slider goes below 0.6%, the green frame moves to the user's side with a prompt that the fee is already below the benchmark and projected to leave HK$… more in the long run; at exactly 0.6% both sides are green-framed with an equal-amount prompt; negative figures or HK$0 never appear. Charts lock both axes and hide the toolbar, so mobile scrolling does not trigger zoom and titles stay unobscured.

4. **Newcomer Checklist**:
A 7-item tickable checklist covering looking up the trustee and fund (eMPF app / annual benefit statement), balance, fees, risk level, and consolidating personal accounts.
Ticking updates a progress bar and "X / 7 items ready" live; from 4/7 items the prompt turns green, encouraging the user to enter professional mode to compare fund performance and fees; completing all items shows a separate completion prompt.

5. **Common Misconceptions**:
10 collapsible FAQs, with the 4 core questions first: whether to switch to a conservative fund immediately after a fall, the impact of a 1% fee, consolidating old accounts after changing jobs, and how to judge whether portfolio risk is reasonable (using the DIS allocation logic as an objective reference).
The rest cover whether the highest past return is best, whether an employer-chosen scheme needs no attention, whether young people should buy only equity funds, the Employee Choice Arrangement (semi-portability), and withdrawal age (generally 65, with statutory exceptions such as early retirement at 60 or permanent departure from Hong Kong).
One combined FAQ, "Unemployed, self-employed, or wanting to save extra (TVC) — how should MPF be handled?", covers in three points: unemployment / job-change gaps, the self-employed 5% contribution limits, and Tax Deductible Voluntary Contributions (TVC) withdrawal restrictions, the HK$60,000 annual tax-deduction cap (shared with qualifying deferred annuities), and the withdrawal flexibility of ordinary voluntary contributions (VC).

6. **Handover to Professional Mode**:
A single call to action at the bottom of the page, "前往專業版分析我的基金" (Go to professional mode to analyse my fund), scrolls automatically to the top of professional mode and carries the age, monthly contribution, and balance entered in beginner mode into the professional sidebar via session state — no re-typing — with a carried-over prompt shown in the sidebar.
Developer toolbars such as Fork / GitHub are hidden site-wide; the professional mode mobile sidebar expand button is grey-framed with a near-transparent background, hiding on scroll down and reappearing on scroll up. All professional-mode charts likewise lock their axes and hide their toolbars to prevent scroll mis-taps.


---

## Beginner Mode Visual Interface

Mobile view, split into sections 01–05:

| 01 · 3-Minute Newcomer Guide | **01 · Self-Employed Example** |
|---|---|
| <img width="300" alt="Beginner mode mobile: 3-minute newcomer guide" src="screenshots/beginner-mobile/01-guide.png" /> | <img width="300" alt="Beginner mode: self-employed selected, trustee unknown, default arrangement (DIS)" src="screenshots/beginner-mobile/01-guide-self-employed.png" /> |
| **02 · How MPF Works** | **02 · Common Fund Types** |
| <img width="300" alt="Beginner mode mobile: how MPF works" src="screenshots/beginner-mobile/02-how-it-works.png" /> | <img width="300" alt="Beginner mode mobile: common fund types" src="screenshots/beginner-mobile/02-fund-types.png" /> |
| **03 · Why Fees Matter** | **03 · Fee Impact Chart** |
| <img width="300" alt="Beginner mode mobile: fee calculator" src="screenshots/beginner-mobile/03-fee-calculator.png" /> | <img width="300" alt="Beginner mode mobile: fee impact chart" src="screenshots/beginner-mobile/03-fee-chart.png" /> |
| **04 · Newcomer Checklist** | **05 · Common Misconceptions** |
| <img width="300" alt="Beginner mode mobile: newcomer checklist" src="screenshots/beginner-mobile/04-checklist.png" /> | <img width="300" alt="Beginner mode mobile: common misconceptions" src="screenshots/beginner-mobile/05-misconceptions.png" /> |

---
## Professional Mode

###  Key Design Principles

* **Zero AI latency, 100% deterministic financial maths**: No reliance on slow generative AI that can hallucinate; everything uses `NumPy-Financial` and `Pandas` for millisecond-level, precise compounding and weighted calculations, so every slider movement responds instantly.
* **A streamlined five-tab flow that follows the decision journey**: Ordered around how Hong Kong employees actually think — **individual and multi-fund compounding comparison** ➔ **rebalancing the existing portfolio** ➔ **live global market temperature** ➔ **Hong Kong-wide trustee data and four-quadrant insights** ➔ **MPF practical guide** — logically connected, with no overlapping features.
* **Intuitive interaction starting from age**: Users do not need to work out how many years remain until the statutory MPF withdrawal age of 65; they simply enter their current age and the system converts it into the remaining compounding horizon.
* **Persistent context across tabs and newcomer guidance**: To address the mobile sidebar being collapsed by default and easily missed, a prominent "current simulation settings" status bar sits at the top of the main content and the `>>` expand button at the top left is highlighted, so newcomers see at once how to enter their details and can check their settings whenever they switch tabs.
* **Dual-mode scientific comparison (isolating fees vs. testing the fund manager)**:
  * **Mode A (Same-Market Assumption)**: Presets a reasonable pre-fee market return by fund category (7.5% equity, 5.5% mixed assets, 2.5% bond/conservative) to isolate the deterministic erosion that different trustees' management fees (FER) cause to long-term assets.
  * **Mode B (Past 5-Year Actual Annualised Return)**: Applies the geometric-mean annualised net return (CAGR) calculated from the MPFA's official calendar-year figures (already net of each fund's management fee, with no double deduction), objectively testing whether an active fund's higher fees genuinely translate into outperformance versus peers.
* **Switching logic matched to Hong Kong trustee apps**: The rebalancing calculator not only computes buy/sell differences but also converts them into the "percentage of that fund to switch out (%)", with one-click UTF-8 CSV export, so users can fill in their trustee app's fund-switching screen by direct reference.
* **Dual-theme and mobile-responsive adaptation**: Built entirely on Streamlit's native theme variables, adapting cleanly to Light Mode and Dark Mode, with `@media (max-width: 768px)` optimising title spacing and font proportions on mobile screens.

---

###  Five Core Modules

1. **My Fund vs. Peers (including cross-trustee multi-fund comparison) (`1. 我的基金與同類對比`)**:
   * Pre-loaded with the latest official data for **446 registered constituent funds across all 11 Hong Kong trustees** (with support for uploading the MPFA's `Fund_Information_Table_result.xlsx` at any time, automatically skipping header rows and calculating 5-year compound annualised returns).
   * Supports 1-on-1 comparison against the **lowest-FER fund in the same category**, the **Hong Kong DIS statutory fee cap (0.95%)**, and **any custom fund** (automatically pinning funds within the current trustee to the top, for simulating in-employment internal switching), with a plain-language formula strip breaking down "total principal contributed" versus "projected compounding returns".
   * An integrated **cross-trustee multi-fund compounding comparison** below lets users select up to **5 funds** from any trustees across Hong Kong and compare compounding trajectory curves and core parameters side by side.
2. **MPF Portfolio One-Click Rebalance Calculator (`2. 強積金組合一鍵重整`)**:
   * Freely multi-select constituent funds under a trustee, with one-click reference allocation templates for aggressive / balanced / conservative profiles.
   * Automatically calculates the portfolio's weighted-average FER and generates concrete switch-in / switch-out amounts plus trustee-app operation percentage references, with one-click CSV instruction-sheet export.
3. **Live Global Market Overview & Discipline Prompts (`3. 實時環球市場概況`)**:
   * Tracks **global equities (`ACWI`)**, **US equities (`^GSPC`)**, **Hong Kong equities (`^HSI`)**, and **global volatility (`^VIX`)** via `yfinance` (cached hourly).
   * Semi-circular temperature gauges visualise each market's **52-week range position (%)**, alongside **200-day moving average** trend charts and objective discipline prompts tied to the user's years remaining to age 65 (with formulas and benchmark limitations stated openly, and absolutely no short-term trading signals).
4. **Trustee Statistics & Four-Quadrant Insights (`4. 各受託人數據與透視`)**:
   * Full tables and bar charts of average FER, minimum FER, and average 5-year annualised returns across all 11 Hong Kong trustees, filterable by equity funds / mixed-asset funds / bond and money-market funds to avoid distortion from cross-category comparison.
   * An integrated **"return vs. fees" four-quadrant scatter plot** for mainstream Hong Kong trustee funds, highlighting the user's current holding so its value-for-money position among peers is clear at a glance.
5. **MPF Guide & Practical Instructions (`5. MPF 指引與操作指南`)**:
   * Eight interactive hover cards summarising MPFA public guidance, covering how FER is deducted, the DIS automatic de-risking mechanism, interpreting risk levels (1–7), the Employee Choice Arrangement (semi-portability), **eMPF** personal-account consolidation, rebalancing timing, and a TVC tax-deduction cap quick reference.


---

###  Tech Stack & Local Setup

* **Frontend & visualisation**: `Streamlit` + `Plotly` (custom responsive CSS folder-style tabs, semi-circular gauges, and hover-glow cards)
* **Financial & data processing**: `Pandas`, `NumPy`, `NumPy-Financial`, `OpenPyXL`, `yfinance`

```bash
# 1. Clone the repository
git clone https://github.com
cd hk-mpf-analyzer

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the web app locally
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

這個專案最初是為了**方便我自己評估目前公司選擇的MPF計劃，及其他受託人基金、規劃資產配置**而開發；後來看到身邊許多朋友與同事同樣對MPF一知半解，便決定將它打造成一個**集「數據查詢、複利試算、組合重整、市場溫度、實際科普」於一體的免費開源網頁工具**，能夠讓大家在手機或電腦上都能一秒看清自己的強積金狀況。

***更新***：由於初版朋友試用後反映内容太專業，對於完全不懂強積金的小白來説有一定的閲讀難度。因此新增入門版做科普入口，預設開啟；專業版原有五大分頁、側邊欄與試算邏輯完整保留，可在頁面頂部以「入門版／專業版」切換。入門版全部使用書面語，保證不懂廣東話也看得懂；內容只作教育說明，試算為假設情境，不保證回報，亦不構成投資建議，不推薦買入任何特定基金。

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


### 專業版視覺界面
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


