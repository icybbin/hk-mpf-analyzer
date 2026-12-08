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
            return f"🟢 買入 / 轉入 +HK${diff:,.0f}"
        elif diff < -100:
            return f"🔴 賣出 / 轉出 -HK${abs(diff):,.0f}"
        else:
            return "⚪ 維持不變"

    df["操作建議"] = df["調整金額(HK$)"].apply(get_action)
    return df, total_amount, total_target_pct
