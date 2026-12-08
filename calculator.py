# 1.金融計算與規則引擎：core/calculator.py
# 檔案完全不依賴網頁框架，純粹負責精準的月度複利扣費計算，並內建香港 MPF 本地化規則引擎（取代 AI 給出確定性診斷）：
import pandas as pd
import numpy_financial as npf

def simulate_mpf_growth(
    initial_balance: float,
    monthly_contribution: float,
    annual_gross_return: float,
    fer_high: float,
    fer_low: float,
    years: int
) -> pd.DataFrame:
    """
    計算高低收費基金在未來 N 年的逐年資產淨值對比（按月複利扣費）
    """
    records = []
    # 轉換為小數
    gross_r = annual_gross_return / 100.0
    net_r_high = (gross_r - (fer_high / 100.0)) / 12.0
    net_r_low = (gross_r - (fer_low / 100.0)) / 12.0

    for year in range(0, years + 1):
        months = year * 12
        if months == 0:
            val_high = initial_balance
            val_low = initial_balance
            principal = initial_balance
        else:
            # 使用 numpy_financial.fv 精準計算月度複利未來值 (pv 與 pmt 需為負數以得正值輸出)
            val_high = -npf.fv(rate=net_r_high, nper=months, pmt=monthly_contribution, pv=initial_balance)
            val_low = -npf.fv(rate=net_r_low, nper=months, pmt=monthly_contribution, pv=initial_balance)
            principal = initial_balance + (monthly_contribution * months)

        records.append({
            "年份": f"第 {year} 年",
            "年數": year,
            "累計投入本金": round(principal, 0),
            f"高收費基金 ({fer_high}%)": round(val_high, 0),
            f"低收費基準 ({fer_low}%)": round(val_low, 0),
            "管理費蠶食差額": round(val_low - val_high, 0)
        })

    return pd.DataFrame(records)

def run_mpf_rule_engine(fer_high: float, years: int, fee_loss: float) -> list[dict]:
    """
    確定性本地規則引擎：根據香港積金局標準給出診斷提示
    """
    alerts = []
    
    # 規則 1：對比香港 DIS（預設投資策略）0.95% 法定上限
    if fer_high > 1.5:
        alerts.append({
            "level": "error",
            "msg": f"🚨 **高收費陷阱警報**：你選擇的基金開支比率（{fer_high}%）遠高於香港 DIS 懶人基金的法定上限（0.95%）。在 {years} 年後，這筆額外費用將吞噬你 **HK${fee_loss:,.0f}** 的退休金。"
        })
    elif fer_high > 0.95:
        alerts.append({
            "level": "warning",
            "msg": f"⚠️ **收費偏高提示**：該基金收費（{fer_high}%）高於 DIS 基準（0.95%）。除非該主動型基金能長期穩定跑贏大市至少 {fer_high - 0.95:.2f}%，否則轉向低收費指數基金更具性價比。"
        })
    else:
        alerts.append({
            "level": "success",
            "msg": f"✅ **低收費優選**：你的基金收費（{fer_high}%）已優於或等於香港 DIS 法定上限（0.95%），複利損耗極低。"
        })

    # 規則 2：時間複利效應提醒
    if years >= 20 and fee_loss > 300000:
        alerts.append({
            "level": "info",
            "msg": f"💡 **複利長尾效應**：超過 20 年的長線投資中，管理費差額已超過 30 萬港元（夠買半層樓首期或多年退休生活費），建議立即檢視受託人是否有同類「追蹤指數基金」。"
        })

    return alerts
