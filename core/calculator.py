# 1.金融計算與規則引擎：core/calculator.py
# 檔案完全不依賴網頁框架，純粹負責精準的月度複利扣費計算，並內建香港 MPF 本地化規則引擎（取代 AI 給出確定性診斷）：
import pandas as pd
import numpy_financial as npf

def load_mpf_data(csv_path: str = "data/mpf_funds.csv") -> pd.DataFrame:
    return pd.read_csv(csv_path)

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
