# 1.金融計算與規則引擎：core/calculator.py
# 檔案完全不依賴網頁框架，純粹負責精準的月度複利扣費計算，並內建香港 MPF 本地化規則引擎（取代 AI 給出確定性診斷）：
import os
import io
import pandas as pd
import numpy_financial as npf

DEFAULT_CSV = """受託人,計劃名稱,基金名稱,基金類別,FER(%),5年年率化回報(%),風險級別
宏利,宏利環球精選（強積金）計劃,宏利MPF北美股票基金,北美股票,1.76,12.8,6
宏利,宏利環球精選（強積金）計劃,宏利MPF國際股票基金,環球股票,1.76,9.4,5
宏利,宏利環球精選（強積金）計劃,宏利MPF香港股票基金,香港股票,1.75,-2.1,6
宏利,宏利環球精選（強積金）計劃,宏利MPF康健護理基金,行業股票,1.92,6.5,5
宏利,宏利環球精選（強積金）計劃,宏利MPF核心累積基金,預設投資(DIS),0.77,6.8,4
宏利,宏利環球精選（強積金）計劃,宏利MPF國際債券基金,環球債券,1.25,-1.2,3
宏利,宏利環球精選（強積金）計劃,宏利MPF保守基金,保守基金,0.75,2.1,1
滙豐,滙豐強積金智選計劃,智選北美股票基金,北美股票,0.79,13.5,6
滙豐,滙豐強積金智選計劃,智選環球股票基金,環球股票,0.80,10.2,5
滙豐,滙豐強積金智選計劃,恒指基金,香港股票,0.78,-1.5,6
滙豐,滙豐強積金智選計劃,核心累積基金,預設投資(DIS),0.77,7.1,4
滙豐,滙豐強積金智選計劃,環球債券基金,環球債券,0.79,-0.8,3
永明,永明彩虹強積金計劃,永明強積金美國股票基金,北美股票,1.35,13.1,6
永明,永明彩虹強積金計劃,永明強積金環球股票基金,環球股票,1.42,8.9,5
永明,永明彩虹強積金計劃,永明強積金香港股票基金,香港股票,1.48,-0.9,6
永明,永明彩虹強積金計劃,永明強積金核心累積基金,預設投資(DIS),0.78,6.9,4
友邦,友邦強積金優選計劃,美洲基金,北美股票,0.82,13.2,6
友邦,友邦強積金優選計劃,環球基金,環球股票,0.85,9.8,5
友邦,友邦強積金優選計劃,核心累積基金,預設投資(DIS),0.76,7.0,4
中銀保誠,中銀保誠簡易強積金計劃,中銀保誠北美指數追蹤基金,北美股票,0.99,13.0,6
中銀保誠,中銀保誠簡易強積金計劃,中銀保誠環球股票基金,環球股票,1.55,8.7,5
中銀保誠,中銀保誠簡易強積金計劃,中銀保誠核心累積基金,預設投資(DIS),0.77,6.9,4"""

def load_mpf_data(csv_path: str = "data/mpf_funds.csv") -> pd.DataFrame:
    try:
        if os.path.exists(csv_path):
            df = pd.read_csv(csv_path, on_bad_lines="skip")
            if len(df) >= 5 and "受託人" in df.columns:
                return df
    except Exception:
        pass
    return pd.read_csv(io.StringIO(DEFAULT_CSV))

def simulate_mpf_growth(
    initial_balance: float,
    monthly_contribution: float,
    annual_gross_return: float,
    fer_a: float,
    fer_b: float,
    years: int,
    name_a: str = "你的基金",
    name_b: str = "對比基金"
) -> pd.DataFrame:
    records = []
    gross_r = annual_gross_return / 100.0
    net_r_a = (gross_r - (fer_a / 100.0)) / 12.0
    net_r_b = (gross_r - (fer_b / 100.0)) / 12.0

    for year in range(0, years + 1):
        months = year * 12
        if months == 0:
            val_a = initial_balance
            val_b = initial_balance
            principal = initial_balance
        else:
            val_a = -npf.fv(rate=net_r_a, nper=months, pmt=monthly_contribution, pv=initial_balance)
            val_b = -npf.fv(rate=net_r_b, nper=months, pmt=monthly_contribution, pv=initial_balance)
            principal = initial_balance + (monthly_contribution * months)

        records.append({
            "年數": year,
            "累計投入本金": round(principal, 0),
            f"{name_a} ({fer_a}%)": round(val_a, 0),
            f"{name_b} ({fer_b}%)": round(val_b, 0),
            "資產差距": round(val_b - val_a, 0)
        })

    return pd.DataFrame(records)

def calculate_rebalance(portfolio_df: pd.DataFrame) -> tuple[pd.DataFrame, float, float]:
    """
    純數學資產配置再平衡演算法
    """
    df = portfolio_df.copy()
    total_amount = df["現有金額(HK$)"].sum()
    total_target_pct = df["目標比例(%)"].sum()

    if total_amount <= 0:
        df["現有比例(%)"] = 0.0
        df["目標金額(HK$)"] = 0.0
        df["調整金額(HK$)"] = 0.0
        df["操作建議"] = "請輸入現有金額"
        return df, total_amount, total_target_pct

    df["現有比例(%)"] = (df["現有金額(HK$)"] / total_amount * 100).round(1)
    df["目標金額(HK$)"] = (total_amount * (df["目標比例(%)"] / 100.0)).round(0)
    df["調整金額(HK$)"] = (df["目標金額(HK$)"] - df["現有金額(HK$)"]).round(0)

    def get_action(diff):
        if diff > 100:
            return f"🟢 建議轉入（增持） +HK${diff:,.0f}"
        elif diff < -100:
            return f"🔴 建議轉出（減持） -HK${abs(diff):,.0f}"
        else:
            return "⚪ 比重達標（無需操作）"

    df["操作建議"] = df["調整金額(HK$)"].apply(get_action)
    return df, total_amount, total_target_pct

def parse_uploaded_mpfa_file(uploaded_file) -> pd.DataFrame:
    """
    專為香港積金局(MPFA)匯出的 Fund_Information_Table_result.xlsx / csv 設計的智慧解析器
    """
    filename = uploaded_file.name.lower()
    if filename.endswith(".csv"):
        raw_df = pd.read_csv(uploaded_file, header=None, encoding="utf-8-sig")
    else:
        raw_df = pd.read_excel(uploaded_file, header=None)

    # 1. 自動尋找包含「成分基金」與「受託人/受托人」的真實表頭所在行
    header_row_idx = 0
    for idx, row in raw_df.iterrows():
        row_str = " ".join([str(v) for v in row.values if pd.notna(v)])
        if ("成分基金" in row_str or "Constituent Fund" in row_str) and ("受託人" in row_str or "受托人" in row_str or "Trustee" in row_str):
            header_row_idx = idx
            break

    # 擷取數據列（注意：積金局 Excel 第 14 行與第 15 行可能為雙層表頭，過濾掉「受托人」為空或為年份的行）
    headers = [str(c).replace("\n", "").strip() for c in raw_df.iloc[header_row_idx].values]
    df = raw_df.iloc[header_row_idx + 1:].copy()
    df.columns = [f"{h}_{i}" for i, h in enumerate(headers)] # 加上索引避免重複欄位名衝突

    # 2. 定位關鍵欄位位置
    col_trustee = col_scheme = col_fund = col_cat = col_fer = col_risk = None
    fer_col_idx = None

    for i, col in enumerate(df.columns):
        if "受託人" in col or "受托人" in col or "Trustee" in col:
            col_trustee = col
        elif "計劃" in col or "计划" in col or "Scheme" in col:
            col_scheme = col
        elif ("成分基金" in col or "基金名稱" in col or "Constituent Fund" in col) and "類別" not in col and "类别" not in col:
            col_fund = col
        elif "類別" in col or "类别" in col or "Type" in col or "Category" in col:
            col_cat = col
        elif "風險" in col or "风险" in col or "Risk" in col:
            col_risk = col
        elif "開支比率" in col or "开支比率" in col or "FER" in col:
            col_fer = col
            fer_col_idx = i

    if not (col_trustee and col_fund and col_fer):
        raise ValueError("未能識別必要欄位，請確認上傳的是積金局基金資訊表檔案。")

    res = pd.DataFrame()
    res["受託人"] = df[col_trustee]
    res["計劃名稱"] = df[col_scheme] if col_scheme else df[col_trustee].astype(str) + "強積金計劃"
    res["基金名稱"] = df[col_fund]
    res["基金類別"] = df[col_cat] if col_cat else "未分類"
    res["風險級別"] = df[col_risk] if col_risk else 4
    res["FER(%)"] = pd.to_numeric(df[col_fer].astype(str).str.replace("%", "").str.strip(), errors="coerce")

    # 3. 直接取 FER 欄位右邊緊鄰的最多 5 欄（即最近 5 個年度的歷年回報 %）
    if fer_col_idx is not None and fer_col_idx + 1 < len(df.columns):
        ret_cols = df.columns[fer_col_idx + 1 : fer_col_idx + 6]
        ret_matrix = pd.DataFrame()
        for c in ret_cols:
            ret_matrix[c] = pd.to_numeric(df[c].astype(str).str.replace("%", "").str.strip(), errors="coerce")

        def calc_cagr(row):
            valid_rets = row.dropna().values
            if len(valid_rets) == 0:
                return 0.0
            compound = 1.0
            for r in valid_rets:
                compound *= (1.0 + r / 100.0)
            if compound <= 0:
                return 0.0
            cagr = (compound ** (1.0 / len(valid_rets)) - 1.0) * 100.0
            return round(cagr, 2)

        res["5年年率化回報(%)"] = ret_matrix.apply(calc_cagr, axis=1)
    else:
        res["5年年率化回報(%)"] = 0.0

    # 過濾掉表頭殘留行或無效空行
    res = res.dropna(subset=["受託人", "基金名稱", "FER(%)"]).copy()
    for str_col in ["受託人", "計劃名稱", "基金名稱", "基金類別"]:
        res[str_col] = res[str_col].astype(str).str.strip()

    return res[["受託人", "計劃名稱", "基金名稱", "基金類別", "FER(%)", "5年年率化回報(%)", "風險級別"]]

import yfinance as yf

def fetch_market_thermometer() -> dict:
    """
    透過 yfinance 抓取環球(ACWI)、美股(^GSPC)、港股(^HSI)與恐慌指數(^VIX)的過去一年客觀數據
    計算 52 週價格區間位置 (過去 1 年水位 %) 與 200 天均線狀態
    """
    tickers = {
        "環球股市 (MSCI 基準)": "ACWI",
        "美股 (標普500)": "^GSPC",
        "港股 (恒生指數)": "^HSI",
        "環球波幅 (VIX)": "^VIX"
    }
    results = {}
    for label, symbol in tickers.items():
        try:
            hist = yf.Ticker(symbol).history(period="1y")
            if hist.empty or len(hist) < 20:
                continue
            current_price = float(hist["Close"].iloc[-1])
            prev_close = float(hist["Close"].iloc[-2])
            daily_chg_pct = ((current_price - prev_close) / prev_close) * 100.0
            
            high_1y = float(hist["High"].max())
            low_1y = float(hist["Low"].min())
            percentile_1y = ((current_price - low_1y) / (high_1y - low_1y) * 100.0) if high_1y > low_1y else 50.0
            
            ma_200 = float(hist["Close"].tail(200).mean())
            above_ma200 = current_price >= ma_200

            results[label] = {
                "price": round(current_price, 2),
                "chg_pct": round(daily_chg_pct, 2),
                "percentile_1y": round(percentile_1y, 1),
                "ma_200": round(ma_200, 2),
                "above_ma200": above_ma200,
                "history": hist[["Close"]].copy()
            }
        except Exception:
            continue
    return results

