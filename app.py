import streamlit as st
import plotly.graph_objects as go
from core.calculator import simulate_mpf_growth, run_mpf_rule_engine

# 1. 頁面基本設定（支援手機端寬度自適應）
st.set_page_config(
    page_title="HK MPF 強積金數據分析儀",
    page_icon="📊",
    layout="wide"
)

st.title("📊 香港 MPF 強積金分析儀（純數據版）")
st.caption("毫秒級金融複利運算引擎 • 零 AI 延遲 • 貼合香港積金局規則")

# 2. 側邊欄參數設定（貼合香港打工仔實際情況）
with st.sidebar:
    st.header("⚙️ 你的 MPF 參數設定")
    initial_bal = st.number_input("現有 MPF 總結餘 (HK$)", min_value=0, value=150000, step=10000)
    monthly_pmt = st.number_input("每月總供款（僱主+僱員 HK$）", min_value=0, value=3000, step=500, help="月薪 $30,000 以上法定強制供款總額為 $3,000")
    years = st.slider("距離退休投資年期（年）", min_value=5, max_value=40, value=25, step=1)
    
    st.divider()
    st.subheader("📈 回報與收費假設")
    gross_return = st.slider("預期年化總回報率（扣費前 %）", min_value=2.0, max_value=12.0, value=7.0, step=0.5)
    fer_high = st.slider("對比基金 A：高收費主動基金 FER (%)", min_value=0.5, max_value=2.5, value=1.80, step=0.05)
    fer_low = st.slider("對比基金 B：低收費/DIS 基準 FER (%)", min_value=0.1, max_value=1.5, value=0.95, step=0.05, help="香港預設投資策略(DIS)法定收費上限為 0.95%")

# 3. 執行核心計算
df = simulate_mpf_growth(initial_bal, monthly_pmt, gross_return, fer_high, fer_low, years)
final_row = df.iloc[-1]
col_high_name = f"高收費基金 ({fer_high}%)"
col_low_name = f"低收費基準 ({fer_low}%)"
fee_loss = final_row["管理費蠶食差額"]

# 4. 頂部關鍵指標卡片 (KPI Metrics)
col1, col2, col3 = st.columns(3)
col1.metric(f"{years} 年後低收費組合總值", f"HK${final_row[col_low_name]:,.0f}", f"本金: HK${final_row['累計投入本金']:,.0f}")
col2.metric(f"{years} 年後高收費組合總值", f"HK${final_row[col_high_name]:,.0f}", f"-HK${fee_loss:,.0f} (被管理費吃掉)", delta_color="inverse")
col3.metric("管理費最終蠶食比例", f"{(fee_loss / final_row[col_low_name] * 100):.1f}%", "佔總資產百分比", delta_color="off")

# 5. 規則引擎診斷提示
st.subheader("🔍 系統規則引擎診斷")
alerts = run_mpf_rule_engine(fer_high, years, fee_loss)
for alert in alerts:
    if alert["level"] == "error":
        st.error(alert["msg"])
    elif alert["level"] == "warning":
        st.warning(alert["msg"])
    elif alert["level"] == "success":
        st.success(alert["msg"])
    else:
        st.info(alert["msg"])

# 6. Plotly 互動式雙線對比圖
st.subheader("📉 複利資產差距走勢圖")
fig = go.Figure()

fig.add_trace(go.Scatter(
    x=df["年數"], y=df[col_low_name],
    mode='lines', name=col_low_name,
    line=dict(color='#00CC96', width=3)
))

fig.add_trace(go.Scatter(
    x=df["年數"], y=df[col_high_name],
    mode='lines', name=col_high_name,
    fill='tonexty', fillcolor='rgba(239, 85, 59, 0.2)', # 用半透明紅色填充被吃掉的差額區域
    line=dict(color='#EF553B', width=3)
))

fig.add_trace(go.Scatter(
    x=df["年數"], y=df["累計投入本金"],
    mode='lines', name='累計投入本金',
    line=dict(color='#636EFA', width=2, dash='dash')
))

fig.update_layout(
    xaxis_title="投資年數",
    yaxis_title="預計資產總值 (HK$)",
    hovermode="x unified",
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    margin=dict(l=10, r=10, t=40, b=10)
)
st.plotly_chart(fig, use_container_width=True)

# 7. 可摺疊的詳細年度數據表
with st.expander("📋 查看逐年詳細資產與收費損耗表"):
    st.dataframe(df.drop(columns=["年數"]), use_container_width=True, hide_index=True)
