import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from core.calculator import load_mpf_data, simulate_mpf_growth, calculate_rebalance, parse_uploaded_mpfa_file, fetch_market_thermometer

@st.cache_data(ttl=3600)
def get_live_market_data():
    return fetch_market_thermometer()

st.set_page_config(page_title="香港強積金表現及組合分析工具", layout="wide") 

st.title("香港強積金表現及組合分析工具")
 
st.html("""
<style>
     /* ================= 電腦版專屬排版設定 (螢幕寬度 >= 769px) ================= */
    @media (min-width: 769px) {
        /* 1. 調整電腦版主標題大小與上下間距 */
        h1 {
            font-size: 2.8rem !important;
            padding-bottom: 0.5rem !important;
        }
        /* 2. 調整電腦版頁面左右留白與頂部高度 */
        .block-container {
            padding-top: 3rem !important;
            padding-left: 3rem !important;
            padding-right: 3rem !important;
            max-width: 1400px !important; /* 限制超寬螢幕最大寬度，視覺更集中 */
        }
        /* 3. 調整電腦版立體頁籤的字體與寬度 */
        [role="tab"] {
            padding: 12px 24px !important;
        }
        [role="tab"] p {
            font-size: 16px !important;
        }
    }

    /* ================= 手機端專屬響應式緊湊排版 (螢幕寬度 <= 768px) ================= */
    @media (max-width: 768px) {
        /* 1. 縮小頂部網頁主標題，避免在手機上折成三行 */
        h1 {
            font-size: 1.6rem !important;
            line-height: 1.3 !important;
            text-wrap: balance !important;
        }
        /* 2. 縮小各分頁副標題 */
        h2, h3 {
            font-size: 1.15rem !important;
        }
        /* 入門版開頭標題細過主標題 (1.6rem) */
        .beginner-hero-title {
            font-size: 1.1rem !important;
        }
        /* 入門版 01-05 章節標題明顯大過正文 (1rem)，與內文拉開層級 */
        h3.beginner-section-title {
            font-size: 1.35rem !important;
            margin: 0 0 0.75rem 0 !important;
        }
        /* 章節標題與上方分隔線留白適中，避免太滿 */
        hr.beginner-divider {
            margin: 1rem 0 0.75rem 0 !important;
        }
        /* 3. 縮小立體半框頁籤的內邊距與字體，讓手機橫向滑動更輕巧 */
        [role="tab"] {
            padding: 6px 12px !important;
        }
        [role="tab"] p {
            font-size: 13.5px !important;
        }
        /* 4. 縮小透明數據卡裡的大數字，避免金額過長被截斷 */
        [data-testid="stMetricValue"] {
            font-size: 1.45rem !important;
        }
        [data-testid="stMetricLabel"] p {
            font-size: 13px !important;
        }
        /* 5. 緊湊化第 5 分頁實戰百科卡片的內邊距與字體 */
        .mpf-card {
            padding: 14px 16px 16px 16px !important;
            margin-bottom: 12px !important;
        }
        .mpf-card-title {
            font-size: 14.5px !important;
            margin-bottom: 8px !important;
        }
        .mpf-card-body {
            font-size: 12.5px !important;
            line-height: 1.6 !important;
        }
        /* 6. 收緊手機端主畫面的左右邊距與頂部留白，讓首屏更緊湊 */
        .block-container {
            padding-left: 1rem !important;
            padding-right: 1rem !important;
            padding-top: 1.5rem !important;
        }
    }
    
    /* 分頁列整體底部邊框線（自動適應深淺模式） */
    [role="tablist"] {
        gap: 8px !important;
        border-bottom: 2px solid rgba(128, 128, 128, 0.25) !important;
    }
    /* 未選中的分頁：使用系統次要背景色與文字色 */
    [role="tab"] {
        background-color: var(--secondary-background-color) !important;
        border: 1px solid rgba(128, 128, 128, 0.25) !important;
        border-bottom: none !important;
        border-radius: 8px 8px 0px 0px !important;
        padding: 10px 20px !important;
        color: var(--text-color) !important;
        opacity: 0.75;
        transition: all 0.2s ease !important;
    }
    [role="tab"] p {
        font-size: 16px !important;
        font-weight: 500 !important;
        color: var(--text-color) !important;
    }
    /* 滑鼠懸停效果 */
    [role="tab"]:hover {
        opacity: 1;
        border-color: rgba(239, 85, 59, 0.5) !important;
    }
    /* 當前選中的分頁：高亮半框 + 醒目頂部強調線 */
    [role="tab"][aria-selected="true"] {
        background-color: rgba(239, 85, 59, 0.12) !important;
        border: 1px solid rgba(239, 85, 59, 0.75) !important;
        border-top: 3px solid #EF553B !important;
        border-bottom: none !important;
        opacity: 1;
    }
    [role="tab"][aria-selected="true"] p {
        font-weight: 700 !important;
        color: #EF553B !important;
    }
    /* 隱藏原本的底部細紅線 */
    [data-baseweb="tab-highlight"] {
        display: none !important;
    }
    /* 隱藏開發者框架痕跡（Fork / GitHub / Deploy / 主選單），但唔好成個 header/toolbar 隱藏：
       側邊欄展開按鈕 (>>) 住喺 header 入面，成個隱藏會連展開按鈕一齊消失（手機版尤其明顯）。
       只隱藏工具列入面嘅操作元素，保留含展開按鈕嘅部分。 */
    [data-testid="stDecoration"], [data-testid="stStatusWidget"],
    [data-testid="stToolbarActions"], [data-testid="stAppDeployButton"],
    .stDeployButton, #MainMenu, [data-testid="stMainMenu"], footer {
        display: none !important;
    }
    /* toolbar 其他子元素（Fork / GitHub 等圖示）一律隱藏，唯獨保留側邊欄展開按鈕 */
    [data-testid="stToolbar"] > *:not([data-testid="stSidebarCollapsedControl"]):not([data-testid="stExpandSidebarButton"]):not([data-testid="collapsedControl"]):not(:has([data-testid="stSidebarCollapsedControl"])):not(:has([data-testid="stExpandSidebarButton"])):not(:has([data-testid="collapsedControl"])) {
        display: none !important;
    }
    /* header / toolbar 本身保持可見但透明、唔擋點擊，展開按鈕先至接收點擊 */
    header[data-testid="stHeader"], [data-testid="stToolbar"] {
        visibility: visible !important;
        background: transparent !important;
        pointer-events: none !important;
    }
    /* 左上角側邊欄展開按鈕 (>>)：灰色框低調樣式（無紅框），下滑隱藏、上滑出現（JS 控制） */
    [data-testid="stSidebarCollapsedControl"],
    [data-testid="stExpandSidebarButton"],
    [data-testid="collapsedControl"] {
        visibility: visible !important;
        opacity: 1;
        pointer-events: auto;
        background-color: rgba(128, 128, 128, 0.04) !important;
        border: 1px solid rgba(128, 128, 128, 0.55) !important;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.12) !important;
        border-radius: 8px !important;
        padding: 2px 6px !important;
        margin-top: 4px !important;
        margin-left: 4px !important;
        z-index: 1000001 !important;
        transition: opacity 0.25s ease, transform 0.25s ease !important;
    }

    /* 入門版 01-05 章節標題與分隔線 */
    .beginner-divider {
        border: none !important;
        border-top: 1px solid rgba(128, 128, 128, 0.25) !important;
        margin: 1.5rem 0 1rem 0 !important;
    }
    .beginner-section-title {
        font-size: 1.6rem !important;
        font-weight: 700 !important;
        line-height: 1.3 !important;
        margin: 0 0 1rem 0 !important;
        padding: 0 !important;
    }
</style>
""")


# ================= 入門版（模式切換 + 3分鐘新手導覽，書面語） =================
def render_beginner():
    st.markdown("""
    <div style="position:relative;margin:0.4rem 0 0.2rem 0;padding:1.15rem 1.35rem 1.2rem 1.5rem;border-left:4px solid #EF553B;border-radius:8px;background:linear-gradient(100deg,rgba(239,85,59,0.10) 0%,rgba(239,85,59,0.045) 55%,rgba(239,85,59,0) 100%);">
      <div style="position:absolute;top:0;left:8px;width:calc(38% - 8px);height:1px;background:linear-gradient(90deg,#EF553B,rgba(239,85,59,0));"></div>
      <div style="position:absolute;bottom:0;left:8px;width:calc(38% - 8px);height:1px;background:linear-gradient(90deg,#EF553B,rgba(239,85,59,0));"></div>
      <div class="beginner-hero-title" style="font-size:clamp(1.35rem,3.2vw,1.75rem);font-weight:700;line-height:1.35;margin-bottom:0.65rem;">你每個月都有供強積金，但你知道這些錢去了哪裏嗎？</div>
      <div style="font-size:1rem;line-height:1.75;opacity:0.92;">強積金不是銀行存款，而是你和僱主每月供款，再交由基金投資。基金賺錢，你的帳戶價值會上升；基金虧損，帳戶價值也會下跌。同時，基金每年會收取費用，收費愈高，長遠被蠶食的金額愈多。用 3 分鐘，看看你的強積金目前是什麼狀況。</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('<hr class="beginner-divider"><h3 class="beginner-section-title">01｜3 分鐘新手導覽</h3>', unsafe_allow_html=True)
    with st.container(border=True):
        c1,c2=st.columns(2)
        with c1:
            age=st.slider("1. 你的年齡是多少？",18,64,30,key="beginner_age")
            salary=st.number_input("2. 你的月薪大約是多少？(HK$)",0,200000,20000,1000,key="beginner_salary")
            self_employed=st.checkbox("我是自僱人士（只須自行供款 5%，無僱主供款）",key="beginner_self_employed")
        with c2:
            know_trustee=st.radio("3. 你知道自己使用哪一家受託人嗎？（即哪一家公司負責管理你的強積金）",["知道","不知道","不肯定"],index=None,horizontal=True)
            know_fund=st.radio("4. 你知道自己選擇了什麼基金嗎？",["知道","不知道","使用預設安排"],index=None,horizontal=True)
        years_left=65-age
        if salary==0:
            monthly=0
        elif self_employed:
            monthly=min(salary,30000)*0.05 if salary>=7100 else 0
        else:
            monthly=min(salary,30000)*0.10 if salary>=7100 else min(salary,30000)*0.05
        if salary==0:
            st.success(f"你距離 65 歲還有 **{years_left} 年**。目前月薪為 HK$0，無須作強制性供款；但你過往累積的強積金個人帳戶仍會繼續投資滾存並扣除基金費用，你仍可隨時檢視組合或作自願性供款。")
        elif self_employed:
            st.success(f"你距離 65 歲還有 **{years_left} 年**；按月入估算，你每月自行供款大約 **HK${monthly:,.0f}**（自僱人士只須自行供款 5%，無僱主供款；月入 HK$30,000 或以上，供款上限為 HK$1,500；月入低於 HK$7,100，可免供款）。")
        else:
            st.success(f"你距離 65 歲還有 **{years_left} 年**；按月薪估算，你和僱主每月合共大約供款 **HK${monthly:,.0f}**（月薪 HK$30,000 或以上，合共供款上限為 HK$3,000；月薪低於 HK$7,100，僱員可免供款）。")
        if know_trustee=="知道":
            st.success("第 3 題：很好！知道自己的受託人是檢查的第一步。記下受託人名稱，稍後切換到專業版，即可在側邊欄選擇該受託人，直接比較其旗下基金的表現與收費；也可登入該受託人或「積金易 eMPF」帳戶核對結餘。")
        elif know_trustee=="不知道":
            st.warning("第 3 題：不知道受託人也很常見，很多人入職時由公司安排，之後便沒有再查看。建議先下載「積金易 eMPF」應用程式登入查看，或翻查公司入職文件／周年權益報表，確認受託人是哪一家，這是查看基金和收費的第一步。")
        elif know_trustee=="不肯定":
            st.warning("第 3 題：不肯定受託人是哪一家時，建議先下載「積金易 eMPF」應用程式登入核對，或翻查公司入職文件／周年權益報表確認，避免之後查看基金和收費時找錯帳戶。")
        if know_fund=="知道":
            st.success("第 4 題：你已知道自己選擇了什麼基金。建議記下基金名稱、所佔百分比和每年收費（基金開支比率），稍後可在專業版與同類基金比較。")
        elif know_fund=="不知道":
            st.warning("第 4 題：不知道自己選擇了什麼基金時，可登入「積金易 eMPF」應用程式查看帳戶內的基金名稱和所佔百分比，或查閱周年權益報表；如果你從來沒有作出選擇，資金很可能已按「預設投資策略」（DIS）投資。")
        elif know_fund=="使用預設安排":
            st.info("第 4 題：你使用的很可能是「預設投資策略」（DIS）：這是不清楚如何選擇時的預設安排，年齡愈大，風險會自動逐步降低，收費有法定上限 0.95%。它不代表最適合你，建議登入「積金易 eMPF」查看現有基金組合，再判斷風險水平是否合理。")
    st.markdown('<hr class="beginner-divider"><h3 class="beginner-section-title">02｜強積金運作原理</h3>', unsafe_allow_html=True)
    flow_first="你自行供款 5%" if self_employed else "你供款 5% ＋ 僱主供款 5%"
    flow_steps=[flow_first,"進入強積金帳戶","買入基金","基金投資股票／債券","帳戶價值隨市場升跌","65 歲後提取"]
    flow_arrow='<span class="beginner-flow-arrow" aria-hidden="true"></span>'
    flow_html=flow_arrow.join(f'<span class="beginner-flow-chip">{step}</span>' for step in flow_steps)
    st.markdown(f"""
    <style>
      .beginner-flow{{margin:0.35rem 0 0.9rem 0;display:flex;flex-wrap:wrap;align-items:center;gap:0.45rem;}}
      .beginner-flow-chip{{background:var(--secondary-background-color);color:var(--text-color);border:1px solid rgba(128,128,128,0.35);border-radius:999px;padding:0.32rem 0.7rem;font-weight:700;line-height:1.45;white-space:nowrap;}}
      .beginner-flow-arrow{{color:#9CA3AF;font-weight:700;line-height:1;}}
      .beginner-flow-arrow::before{{content:"→";}}
      @media (max-width:640px){{
        .beginner-flow{{flex-direction:column;flex-wrap:nowrap;align-items:center;gap:0.25rem;}}
        .beginner-flow-chip{{text-align:center;}}
        .beginner-flow-arrow::before{{content:"↓";}}
      }}
    </style>
    <div class="beginner-flow">{flow_html}</div>
    """,unsafe_allow_html=True)
    st.markdown("**影響你帳戶表現的三個關鍵：**")
    if years_left>20:
        third_title="距離退休愈遠，愈有時間消化波動"
        third_body=f"你距離 65 歲還有 {years_left} 年，屬於長線投資期，通常有較充裕的時間消化短期市場波動。"
    elif years_left<=10:
        third_title="接近退休，重點轉向守住本金"
        third_body=f"你距離 65 歲還有 {years_left} 年，投資年期較短，應更重視風險，避免臨近提取前承受過大跌幅。"
    else:
        third_title="距離退休愈遠，愈有時間消化波動"
        third_body=f"你距離 65 歲還有 {years_left} 年，年期愈長愈能承受較大起伏；接近 65 歲時，重點會轉向守住本金。"
    st.markdown(f"""
    <style>
      .beginner-key-card{{min-height:10.25rem;}}
      @media (max-width:760px){{.beginner-key-card{{min-height:0;}}.beginner-key-spacer{{display:none;}}}}
    </style>
    <div style="display:flex;flex-wrap:wrap;gap:0.75rem;margin:0.35rem 0 0.9rem 0;align-items:stretch;">
      <div class="beginner-key-card" style="flex:1 1 220px;border:1px solid rgba(128,128,128,0.35);border-radius:8px;padding:0.9rem 1rem;box-sizing:border-box;">
        <div class="beginner-key-spacer" aria-hidden="true" style="height:1.38rem;margin-bottom:0.5rem;visibility:hidden;"></div>
        <div style="font-weight:700;line-height:1.45;margin-bottom:0.45rem;">會升會跌，不是定期存款</div>
        <div style="line-height:1.65;opacity:0.92;">帳戶價值跟隨基金投資的市場價格浮動，不會固定派息，也不會保本。</div>
      </div>
      <div class="beginner-key-card" style="flex:1 1 220px;border:1px solid rgba(128,128,128,0.35);border-radius:8px;padding:0.9rem 1rem;box-sizing:border-box;">
        <div class="beginner-key-spacer" aria-hidden="true" style="height:1.38rem;margin-bottom:0.5rem;visibility:hidden;"></div>
        <div style="font-weight:700;line-height:1.45;margin-bottom:0.45rem;">短期下跌不等於要立即轉走</div>
        <div style="line-height:1.65;opacity:0.92;">轉換基金等同鎖定當時價格；頻繁追高殺低，反而容易錯過反彈。</div>
      </div>
      <div class="beginner-key-card" style="flex:1 1 220px;border:1px solid rgba(70,130,180,0.45);border-radius:8px;padding:0.9rem 1rem;box-sizing:border-box;background:rgba(70,130,180,0.08);">
        <div style="display:inline-block;font-size:0.78rem;font-weight:700;line-height:1.3;color:#2f6f9f;background:rgba(70,130,180,0.14);border:1px solid rgba(70,130,180,0.35);border-radius:999px;padding:0.12rem 0.55rem;margin-bottom:0.5rem;">你的階段</div>
        <div style="font-weight:700;line-height:1.45;margin-bottom:0.45rem;">{third_title}</div>
        <div style="line-height:1.65;opacity:0.92;">{third_body}</div>
      </div>
    </div>
    """, unsafe_allow_html=True)
    tab_funds,tab_terms=st.tabs(["常見基金種類","核心投資名詞"])
    with tab_funds:
        st.markdown("**我的錢買了什麼？**")
        st.markdown("""
        <table style="width:100%;border-collapse:collapse;margin:0.25rem 0 0.75rem 0;font-size:0.88rem;line-height:1.45;">
          <thead>
            <tr>
              <th style="text-align:left;font-weight:700;color:#000;background:#f0f2f6;border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">基金種類</th>
              <th style="text-align:left;font-weight:700;color:#000;background:#f0f2f6;border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">通俗說明</th>
            </tr>
          </thead>
          <tbody>
            <tr><td style="border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">股票基金</td><td style="border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">主要買股票，長遠增長潛力較高，短期波幅較大</td></tr>
            <tr><td style="border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">混合資產基金</td><td style="border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">股票加債券，風險和回報介乎兩者之間</td></tr>
            <tr><td style="border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">債券基金</td><td style="border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">主要買債券，通常較穩定，長遠增長較慢</td></tr>
            <tr><td style="border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">保守／貨幣市場基金</td><td style="border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">波幅較低，但回報可能追不上通脹</td></tr>
            <tr><td style="border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.45rem;white-space:nowrap;">預設投資策略(DIS)</td><td style="border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">不清楚如何選擇時的預設安排，年齡愈大，風險自動逐步降低</td></tr>
          </tbody>
        </table>
        """, unsafe_allow_html=True)
    with tab_terms:
        st.markdown("**核心投資名詞**")
        st.markdown("""
        <table style="width:100%;border-collapse:collapse;margin:0.25rem 0 0.75rem 0;font-size:0.88rem;line-height:1.45;">
          <thead>
            <tr>
              <th style="text-align:left;font-weight:700;color:#000;background:#f0f2f6;border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">專業名稱</th>
              <th style="text-align:left;font-weight:700;color:#000;background:#f0f2f6;border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">通俗說明</th>
            </tr>
          </thead>
          <tbody>
            <tr><td style="border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">基金開支比率（FER）</td><td style="border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">每年由基金資產扣除的總費用，即基金每年收取的管理成本</td></tr>
            <tr><td style="border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">年率化回報</td><td style="border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">把多年回報攤分為平均每年大約賺多少，不代表每年都一樣</td></tr>
            <tr><td style="border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">組合重整</td><td style="border:1px solid rgba(128,128,128,0.35);padding:0.38rem 0.6rem;">把不同基金的比例調整回你希望的分配</td></tr>
          </tbody>
        </table>
        """, unsafe_allow_html=True)
    st.markdown('<hr class="beginner-divider"><h3 class="beginner-section-title">03｜為什麼收費這麼重要</h3>', unsafe_allow_html=True)
    with st.container(border=True):
        st.write("收費不是一次過扣除，而是每年慢慢扣除，所以很多人平時完全察覺不到。調整以下數字，看看收費高低在長遠會相差多少：")
        suggested_bal=int(round(monthly*12*max(age-22,0)*0.7/10000)*10000) if monthly else int(st.session_state.get("beginner_bal",30000))
        if "beginner_bal" not in st.session_state or st.session_state.get("beginner_bal_suggested")==st.session_state.get("beginner_bal"):
            st.session_state["beginner_bal"]=suggested_bal
        st.session_state["beginner_bal_suggested"]=suggested_bal
        bal=st.number_input("你目前的帳戶結餘大約是多少？(HK$)",0,10000000,step=5000,key="beginner_bal",
                            help="預設結餘會按你的年齡和每月供款粗略估算，方便示範；請改為你帳戶的實際結餘。")
        fee=st.slider("你的基金每年收費大約是多少？(%)",0.2,2.5,1.2,0.1)
        contrib_label="每月自行供款" if self_employed else "每月合共供款"
        st.info(f"以下試算已自動連動你上方的設定：年齡 {age} 歲，距離 65 歲還有 {years_left} 年；{contrib_label} HK${monthly:,.0f}；目前結餘 HK${bal:,.0f}。年齡愈輕、供款年期愈長，收費差距經複利累積後會愈大。")
        def fv(f,years=None):
            r=(0.055-f/100)/12; n=(years_left if years is None else years)*12
            return bal*(1+r)**n + (monthly*((1+r)**n-1)/r if r else monthly*n)
        cur,low=fv(fee),fv(0.6)
        # 收費較低的一方以綠框標示；滑桿低於或等於 0.6% 基準時，邏輯不可反轉，亦不顯示負數
        fee_r=round(fee,1)
        cur_is_low=fee_r<=0.6
        cur_border="1.5px solid #1a9e54" if cur_is_low else "1px solid rgba(128,128,128,.35)"
        cur_color="#1a9e54" if cur_is_low else "#8a8a8a"
        low_border="1px solid rgba(128,128,128,.35)" if fee_r<0.6 else "1.5px solid #1a9e54"
        low_color="#8a8a8a" if fee_r<0.6 else "#1a9e54"
        if fee_r<0.6:
            diff_bg,diff_border="rgba(26,158,84,.12)","rgba(26,158,84,.55)"
            diff_text=f"你的收費已低於 0.6% 低收費基準，長遠預計多 HK${cur-low:,.0f}"
        elif fee_r==0.6:
            diff_bg,diff_border="rgba(26,158,84,.12)","rgba(26,158,84,.55)"
            diff_text="你的收費等於 0.6% 低收費基準，兩者預計金額相同"
        else:
            diff_bg,diff_border="rgba(239,85,59,.12)","rgba(239,85,59,.55)"
            diff_text=f"長遠相差 HK${low-cur:,.0f}"
        st.html(f"""
        <div style="display:flex;gap:10px;flex-wrap:wrap;margin:8px 0;">
          <div style="flex:1 1 140px;border:{cur_border};border-radius:10px;padding:12px;text-align:center;">
            <div style="font-size:13px;opacity:.85;">你的收費 {fee:.1f}% 預計金額</div>
            <div style="font-size:1.35rem;font-weight:700;color:{cur_color};">HK${cur:,.0f}</div>
          </div>
          <div style="flex:1 1 140px;border:{low_border};border-radius:10px;padding:12px;text-align:center;">
            <div style="font-size:13px;opacity:.85;">0.6% 低收費基準預計金額</div>
            <div style="font-size:1.35rem;font-weight:700;color:{low_color};">HK${low:,.0f}</div>
          </div>
        </div>
        <div style="background:{diff_bg};border:1px solid {diff_border};border-radius:10px;padding:10px;text-align:center;font-weight:700;">
          {diff_text}
        </div>""")
        yrs=list(range(years_left+1))
        fig=go.Figure()
        fig.add_trace(go.Scatter(x=yrs,y=[fv(fee,y) for y in yrs],mode="lines",name=f"你的收費 {fee:.1f}%",line=dict(color=cur_color,width=3)))
        fig.add_trace(go.Scatter(x=yrs,y=[fv(0.6,y) for y in yrs],mode="lines",name="0.6% 低收費基準",line=dict(color=low_color,width=3)))
        fig.update_layout(title=dict(text="收費高低對預計結餘的影響",y=0.96,yanchor="top"),
                          xaxis_title="由現在起計的年數",yaxis_title="預計結餘 (HK$)",
                          height=380,margin=dict(l=10,r=10,t=60,b=90),
                          legend=dict(orientation="h",y=-0.32,x=0.5,xanchor="center"))
        fig.update_xaxes(fixedrange=True)
        fig.update_yaxes(fixedrange=True)
        st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False})
        if years_left<15:
            st.caption(f"注意：你距離 65 歲只有 {years_left} 年，複利累積時間較短，所以差距看似較小；這不代表收費不重要，供款年期愈長，差距會愈大。")
        st.caption("以上按扣除費用前年回報 5.5% 試算，只用作示範收費的影響，不是保證回報，也不構成投資建議。")
    st.markdown('<hr class="beginner-divider"><h3 class="beginner-section-title">04｜新手檢查清單</h3>', unsafe_allow_html=True)
    with st.container(border=True):
        checks=["我使用哪一家受託人？（可在積金易應用程式／周年權益報表查閱）","我買了哪幾隻基金？各佔多少百分比？","基金每年收費（基金開支比率）是多少？","基金主要買股票、債券，還是兩者都有？","以我的年齡來看，這個風險水平是否合理？","我有沒有舊僱主留下的個人帳戶尚未整合？","我是否一直使用預設安排，但從來沒有查看過？"]
        done=sum(1 for i,q in enumerate(checks,1) if st.checkbox(f"{i}. {q}",key=f"beginner_check_{i}"))
        st.progress(done/len(checks),text=f"已完成 {done} / {len(checks)} 項準備")
        if done==len(checks):
            st.success("你已完成全部準備，可以點擊下方按鈕進入專業版進行診斷。")
        elif done>=4:
            st.success("你已掌握超過一半的關鍵資料！現在點擊下方按鈕進入專業版，就可以直接對比你的基金表現與收費；未完成項目可之後再補查。")
        elif done>0:
            st.caption("逐項查清並勾選，完成過半後便具備進入專業版分析的基礎資料。")
    st.markdown('<hr class="beginner-divider"><h3 class="beginner-section-title">05｜新手常見誤區</h3>', unsafe_allow_html=True)
    faqs=[
          ('強積金下跌了，是否應該立即轉去保守基金？','不一定。在低位轉出等於鎖定虧損；應先考慮距離退休還有多少年，以及原本的風險水平是否合理。'),
          ('收費只是 1%，應該沒有什麼影響吧？','每年收取 1%、供款幾十年，在複利效應下可以相差幾十萬港元，上面的試算便可以看見。'),
          ('轉工後，舊公司的強積金會自動轉走嗎？需要整合嗎？','不會自動合併。離開舊僱主後，舊帳戶一般會成為個人帳戶，資金不會被沒收；但帳戶散落多處容易忘記，也難以統一查看基金和收費。可考慮把舊個人帳戶整合到現有帳戶，整合前先比較收費和基金選擇。\n\n**補充（飲食業／建造業適用）**：如果你屬於這兩個行業並參加了「行業計劃」，在同一行業轉工且新舊僱主使用同一計劃時，便無須重新開戶或整合，可直接沿用同一帳戶累積供款。'),
          ('怎樣判斷自己的組合風險是否合理？','可參考「預設投資策略」（DIS）的配置邏輯作為客觀基準：50 歲前較重股票以追求增長，50 歲後隨年齡增長自動逐年降低風險。把自己組合的股票比例與同年齡階段的 DIS 大致比較，便可初步判斷風險是否明顯偏高或偏低；這只是參考，不構成投資建議。'),
          ('過去回報最高的基金，是否就是最好？','不是。過去表現不代表將來，必須連同收費、風險和基金類型一併考慮。'),
          ('公司已替我選好，我是否不用理會？','不是。帳戶裏的是你的退休金，至少應每年查看一次結餘、基金和收費。'),
          ('年輕人是否一定要全部買股票基金？','不一定，要視乎你承受市場波動的能力；年輕人通常可承受較高風險，但不代表要把全部資金投入股票基金。'),
          ('「半自由行」是什麼？','每年可把現職帳戶中僱員供款的部分，轉到其他受託人一次；舊公司的個人帳戶則可隨時整合。'),
          ('什麼時候才可以提取強積金？離職後可以提取嗎？','一般須年滿 65 歲才可提取，離職本身不是提取理由。只有符合法定特定情況才可提早提取，例如年滿 60 歲提早退休並聲明不再受僱或自僱、永久離開香港等，申請時須提交證明文件。'),
          ('無業、自僱人士或想額外儲蓄（TVC），強積金應該怎樣處理？','- **無業／轉工空窗期**：無須作強制性供款，但現有帳戶不會停止運作，仍會隨市場升跌及每年扣除基金費用；你依然可以登入「積金易 eMPF」整合帳戶或轉換基金。\n- **自僱人士**：年滿 18 歲至未滿 65 歲的自僱人士仍須參與強積金，按入息自行供款 5%，無僱主供款，並設有供款上下限（月入低於 HK$7,100 可免供款；月入 HK$30,000 或以上，供款上限為 HK$1,500）。\n- **額外供款／TVC**：如想增加退休儲蓄，可開立「可扣稅自願性供款（TVC）」帳戶，同樣須待年滿 65 歲或符合特定情況方可提取；有應課稅入息者，每年最高可享 HK$60,000 扣稅額（與合資格延期年金共用上限）。如不需要扣稅但想保留提取彈性，則可留意一般自願性供款（VC）。')]
    for q,a in faqs:
        with st.expander(q): st.write(a)
    st.divider()
    st.write("了解基本概念之後，可以前往專業版，查看你的基金收費是否偏高，以及與同類基金比較的結果。")
    def _go_pro():
        st.session_state["pro_initial_bal"]=int(bal)
        st.session_state["pro_monthly_pmt"]=int(round(monthly))
        st.session_state["pro_current_age"]=int(age)
        st.session_state["mpf_carried"]=True
        st.session_state["mpf_mode"]="專業版"
        st.session_state["mpf_scroll_top"]=True
    st.button("👉 前往專業版分析我的基金",type="primary",on_click=_go_pro)
    st.caption("本頁只作教育和試算用途，不構成投資建議。")

mode=st.radio("選擇模式",["入門版","專業版"],horizontal=True,key="mpf_mode",help="入門版：通俗科普＋3分鐘導覽；專業版：原有五大分析功能")
if mode=="入門版":
    render_beginner(); st.stop()
if st.session_state.pop("mpf_scroll_top",False):
    components.html("""<script>
    const scrollTop=()=>{try{const d=window.parent.document;
      d.querySelectorAll('[data-testid="stAppViewContainer"],[data-testid="stMain"],section.main,.main').forEach(e=>{e.scrollTop=0;e.scrollTo&&e.scrollTo(0,0);});
      if(d.documentElement)d.documentElement.scrollTop=0;
      if(d.body)d.body.scrollTop=0;
      window.parent.scrollTo(0,0);}catch(e){}};
    [0,100,300,600,1000].forEach(t=>setTimeout(scrollTop,t));
    </script>""",height=0)

# 側邊欄展開按鈕 (>>)：下滑隱藏、上滑出現（接近頂部時顯示）
components.html("""<script>
(function(){try{
  const w=window.parent, d=w.document;
  if(w.__mpfSidebarBtnHandler) d.removeEventListener('scroll',w.__mpfSidebarBtnHandler,true);
  if(w.__mpfSidebarBtnTimer) clearInterval(w.__mpfSidebarBtnTimer);
  let lastY=0, hidden=false;
  const btn=()=>d.querySelector('[data-testid="stSidebarCollapsedControl"],[data-testid="stExpandSidebarButton"],[data-testid="collapsedControl"]');
  const apply=()=>{const b=btn(); if(!b) return;
    b.style.setProperty('opacity',hidden?'0':'1','important');
    b.style.setProperty('transform',hidden?'translateY(-160%)':'translateY(0)','important');
    b.style.setProperty('pointer-events',hidden?'none':'auto','important');};
  const handler=(e)=>{let y=0; const t=e.target;
    const isMain=t===d||t===d.documentElement||t===d.body||(t&&t.matches&&t.matches('[data-testid="stAppViewContainer"],[data-testid="stMain"],section.main,.main'));
    if(!isMain) return;
    if(t&&typeof t.scrollTop==='number') y=t.scrollTop;
    else y=w.scrollY||d.documentElement.scrollTop||0;
    if(y<80){hidden=false; lastY=y;}
    else if(y>lastY+5){hidden=true; lastY=y;}
    else if(y<lastY-5){hidden=false; lastY=y;}
    apply();};
  w.__mpfSidebarBtnHandler=handler;
  d.addEventListener('scroll',handler,true);
  w.__mpfSidebarBtnTimer=setInterval(apply,600);
  apply();
}catch(e){}})();
</script>""",height=0)

# 側邊欄最上方：官方真實數據導入區
with st.sidebar:
    st.header(" 0. 匯入積金局最新官方數據")
    uploaded_file = st.file_uploader(
        "上傳積金局強積金基金平台最新CSV/Excel文件",
        type=["csv", "xlsx", "xls"],
        help="前往積金局強積金基金平台匯出全港基金列表後直接拖入此處，系統將自動覆蓋預設數據。"
    )
    
    # 新增：積金局官網一鍵跳轉按鈕與 3 步操作提示
    st.link_button(
        "🔗 前往積金局強積金基金平台",
        "https://mfp.mpfa.org.hk/tch/mpp_index.jsp",
        type="primary",
        use_container_width=True
    )
    with st.expander("如何下載最新官方報表？", expanded=False):
        st.markdown("""
        1. 點擊上方按鈕進入積金局基金平台，選擇 **「基金資訊表」**；
        2. 點擊頁面右側 **「下載/列印」**；
        3. 將csv文件上傳至上方框內即可自動更新。
        """)

# 決定數據來源（優先使用用戶上傳的官方最新檔案）
if uploaded_file is not None:
    try:
        df_funds = parse_uploaded_mpfa_file(uploaded_file)
        st.success(f"🟢 **已成功載入官方最新全量數據**：共 **{len(df_funds)}** 隻註冊成分基金（涵蓋 {df_funds['受託人'].nunique()} 間受託人）")
    except Exception as e:
        st.error(f"❌ 檔案解析失敗：{e}")
        df_funds = load_mpf_data()
else:
    df_funds = load_mpf_data()
    st.info(f" **已載入預設全港註冊基金庫**（共 **{len(df_funds)}** 隻基金，涵蓋 {df_funds['受託人'].nunique()} 間受託人）。如需更新最新季度報表，可隨時在左側上傳積金局匯出的 CSV/Excel")

# 側邊欄：個人基本參數（接續原本的 sidebar 內容）
with st.sidebar:
    st.divider()
    st.header(" 1. 你的個人 MPF 概況")
    if st.session_state.get("mpf_carried"):
        st.success("已自動帶入你在入門版填寫的年齡、每月供款與結餘，可在此直接修改。")
    st.session_state.setdefault("pro_initial_bal",30000)
    st.session_state.setdefault("pro_monthly_pmt",3000)
    st.session_state.setdefault("pro_current_age",30)
    initial_bal = st.number_input(
        "現有MPF總結餘 (HK$)",
        min_value=0, step=5000, key="pro_initial_bal",
        help="請輸入你目前所有強積金帳戶（包括現職供款帳戶及舊公司個人帳戶）的總結餘。"
    )
    monthly_pmt = st.number_input(
        "每月總供款（僱主+僱員 HK$）",
        min_value=0, step=500, key="pro_monthly_pmt",
        help="僱主與僱員各供有關入息的5%；月入HK$30,000或以上，雙方各自上限為HK$1,500（合共每月HK$3,000）。"
    )
    current_age = st.slider(
        "你目前的年齡",
        min_value=18, max_value=64, step=1, key="pro_current_age",
        help="根據香港強積金法例，一般須年滿65歲才可提取強積金。系統會自動以「65 歲 - 目前年齡」計算剩餘滾存年期。"
    )
    years = 65 - current_age
    st.caption(f"（距離65歲法定提取年齡還有**{years}**年複利滾存期）")

    
    st.divider()
    st.header(" 2. 選擇你目前持有的基金")
    trustees = df_funds["受託人"].unique().tolist()
    default_idx = trustees.index("宏利") if "宏利" in trustees else 0
    selected_trustee = st.selectbox("你的受託人", trustees, index=default_idx)
    
    trustee_funds = df_funds[df_funds["受託人"] == selected_trustee]
    selected_fund_name = st.selectbox("選擇你的成分基金", trustee_funds["基金名稱"].tolist())
    
    # 獲取所選基金的真實數據
    my_fund = trustee_funds[trustee_funds["基金名稱"] == selected_fund_name].iloc[0]
    st.info(f"**基金類別**：{my_fund['基金類別']}\n\n**真實收費 (FER)**：{my_fund['FER(%)']}%\n\n**5年年率化回報**：{my_fund['5年年率化回報(%)']}%")

# 在正文分頁上方加入醒目引導提示條，防止新手忽略左側邊欄
st.markdown(f"""
<div style="background-color: var(--secondary-background-color); border: 1px solid rgba(239, 85, 59, 0.45); border-left: 5px solid #EF553B; padding: 12px 16px; border-radius: 8px; margin-bottom: 16px; font-size: 14px; color: var(--text-color); line-height: 1.6;">
    👈 <b>新手使用提示：請點擊左上角 <code>&gt;&gt;</code> 打開側邊欄，輸入你的個人資料以開始試算</b><br>
    <span style="opacity: 0.85; font-size: 13px;"> <b>當前試算條件</b>：{current_age}歲（距65歲還有 <b>{years}年</b>）｜現有結餘 <b>HK${initial_bal:,.0f}</b>｜月供 <b>HK${monthly_pmt:,.0f}</b>｜持有：<b>【{selected_trustee}】{selected_fund_name}</b></span>
</div>
""", unsafe_allow_html=True)

# 建立三大功能分頁
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    " 1. 我的基金與全港同類對比",
    " 2. 強積金組合一鍵重整",
    " 3. 實時環球市場概況",
    " 4. 各受託人數據與透視",
    " 5. MPF指引與操作指南",
])

# ================= 分頁 1：真實基金收費對決 =================
with tab1:
    st.subheader(f" {selected_trustee}《{selected_fund_name}》表現與收費實測")
    
    # 自動找出同類別中 FER 最低的基金作為對比基準
    same_cat_funds = df_funds[df_funds["基金類別"] == my_fund["基金類別"]].sort_values("FER(%)")
    best_fer_fund = same_cat_funds.iloc[0]
    
    # 根據基金類別自動設定合理的市場扣費前基準回報率
    cat_str = str(my_fund["基金類別"])
    if "股票" in cat_str:
        default_gross = 7.5
    elif "混合" in cat_str or "預設投資" in cat_str:
        default_gross = 5.5
    else:
        default_gross = 2.5

    col_ctrl1, col_ctrl2 = st.columns(2)
    with col_ctrl1:
        st.markdown("#### 1. 選擇對比對象：")
        compare_mode = st.radio(
            "選擇對比對象",
            [f"同類最低開支：{best_fer_fund['受託人']} - {best_fer_fund['基金名稱']} (FER {best_fer_fund['FER(%)']}%)",
             "香港 DIS 懶人基金法定上限 (FER 0.95%)",
             "自選指定基金（如宏利內部轉換或特定同業基金）"],
            horizontal=False,
            label_visibility="collapsed"
        )
        
        # 若用戶選擇「自選指定基金」，則展開下拉選單（優先顯示同受託人及同類別基金方便挑選）
        custom_target_fund = None
        if "自選指定基金" in compare_mode:
            # 排序邏輯：當前受託人基金排最前，其次為同類別基金
            sorted_candidates = df_funds.copy()
            sorted_candidates["優先級"] = (
                (sorted_candidates["受託人"] == selected_trustee).astype(int) * 2 +
                (sorted_candidates["基金類別"] == my_fund["基金類別"]).astype(int)
            )
            sorted_candidates = sorted_candidates.sort_values(["優先級", "FER(%)"], ascending=[False, True])
            sorted_candidates["顯示名稱"] = sorted_candidates["受託人"] + " - " + sorted_candidates["基金名稱"] + " (FER " + sorted_candidates["FER(%)"].astype(str) + "%)"
            
            chosen_label = st.selectbox(
                "請選擇要對比的目標基金（已優先置頂你所屬受託人及同類基金）：",
                options=sorted_candidates["顯示名稱"].tolist(),
                index=1 if len(sorted_candidates) > 1 else 0
            )
            custom_target_fund = sorted_candidates[sorted_candidates["顯示名稱"] == chosen_label].iloc[0]

    with col_ctrl2:
        st.markdown("#### 2. 選擇回報計算基準：")
        sim_mode = st.radio(
            "選擇回報計算基準",
            ["模式 A：同市場假設（純比較管理費開支差距）",
             "模式 B：過往 5 年實際年率化回報（反映基金經理表現）"],
            horizontal=False,
            label_visibility="collapsed"
        )

    if "DIS" in compare_mode:
        target_name = "DIS 基準"
        target_fer = 0.95
        target_hist_ret = 6.5
    elif "自選指定基金" in compare_mode and custom_target_fund is not None:
        target_name = f"{custom_target_fund['受託人']}-{custom_target_fund['基金名稱'][:10]}"
        target_fer = float(custom_target_fund["FER(%)"])
        target_hist_ret = float(custom_target_fund["5年年率化回報(%)"])
    else:
        target_name = f"{best_fer_fund['受託人']}(同類最低)"
        target_fer = float(best_fer_fund["FER(%)"])
        target_hist_ret = float(best_fer_fund["5年年率化回報(%)"])

    my_fer = float(my_fund["FER(%)"])
    my_hist_ret = float(my_fund["5年年率化回報(%)"])

    if "模式 A" in sim_mode:
        assumed_return = st.slider(
            f"設定該市場預期年化總回報（扣費前 %，已按「{cat_str}」自動預設為 {default_gross}%）",
            1.0, 15.0, default_gross, 0.5
        )
        df_sim = simulate_mpf_growth(
            initial_bal, monthly_pmt, assumed_return,
            my_fer, target_fer, years,
            name_a=my_fund["基金名稱"], name_b=target_name
        )
        col_a = f"{my_fund['基金名稱']} ({my_fer}%)"
        col_b = f"{target_name} ({target_fer}%)"
    else:
        # 專業金融細節：積金局公布的歷年回報已是「扣費後淨回報」，因此將 fer 傳入 0 避免重複扣費
        st.caption(f"**真實歷史淨回報對比**：你的基金過去5年的年率化淨回報為 **{my_hist_ret}%** vs 對比對象為 **{target_hist_ret}%**（官方數據已扣除各自管理費）")
        df_sim = simulate_mpf_growth(
            initial_bal, monthly_pmt, annual_gross_return=0.0,
            fer_a=-my_hist_ret, fer_b=-target_hist_ret, years=years,
            name_a=my_fund["基金名稱"], name_b=target_name
        )
        col_a = f"{my_fund['基金名稱']} ({-my_hist_ret}%)"
        col_b = f"{target_name} ({-target_hist_ret}%)"
        # 修正圖例顯示標籤為正數回報率
        clean_col_a = f"{my_fund['基金名稱']} (5年年化 {my_hist_ret}%)"
        clean_col_b = f"{target_name} (5年年化 {target_hist_ret}%)"
        df_sim = df_sim.rename(columns={col_a: clean_col_a, col_b: clean_col_b})
        col_a, col_b = clean_col_a, clean_col_b

    st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)

    last_row = df_sim.iloc[-1]
    diff_val = last_row["資產差距"]
    total_principal = last_row["累計投入本金"]
    my_profit = last_row[col_a] - total_principal
    target_profit = last_row[col_b] - total_principal

    st.markdown("""
    <div style="background-color: var(--secondary-background-color); border-left: 4px solid #EF553B; padding: 10px 14px; border-radius: 6px; margin-bottom: 14px; font-size: 14.5px; color: var(--text-color);">
        💡 <b>數字關係速讀</b>：<b>預計最終總值</b> ＝ <b>累計投入純本金</b>（現有結餘＋未來供款） ＋ <b>預計複利總收益</b>（錢滾錢賺取的回報）
    </div>
    """, unsafe_allow_html=True)


    # 第一排：預計總結餘對比
    m1, m2, m3 = st.columns(3)
    with m1.container(border=True):
        st.metric(
            f"{years}年後《{my_fund['基金名稱']}》預計總值",
            f"HK${last_row[col_a]:,.0f}",
            help="假設按上述回報率及開支比率每年複利滾存，到 65 歲退休時該基金帳戶預計累積的總金額（本金＋收益）。"
        )
    with m2.container(border=True):
        st.metric(
            f"{years}年後《{target_name}》預計總值",
            f"HK${last_row[col_b]:,.0f}",
            help="在完全相同的本金與每月供款條件下，若改為持有對比基金，65 歲退休時預計累積的總金額。"
        )
    with m3.container(border=True):
        if "模式 A" in sim_mode:
            if diff_val > 0:
                st.metric("因基金開支較高而少賺", f"-HK${diff_val:,.0f}", "建議考慮整合或轉移至低收費基金", delta_color="inverse", help="兩隻基金在相同市場表現下，純粹因為你的基金每年收取較高管理費（FER）而導致退休時少拿的金額。")
            else:
                st.metric("管理費成本優勢", f"+HK${abs(diff_val):,.0f}", "你已持有該類別最低收費基金！", help="你的基金開支比率已低於或等於對比基金，長線節省了這筆管理費開支。")
        else:
            if diff_val > 0:
                st.metric("按過往表現推算落後", f"-HK${diff_val:,.0f}", "高開支未能跑贏同類低收費基金", delta_color="inverse", help="按過去 5 年實際年率化淨回報推算，你的基金累積總值落後於對比基金的差額。")
            else:
                st.metric("按過往表現推算領先", f"+HK${abs(diff_val):,.0f}", "過往 5 年表現成功跑贏對比基金！", help="按過去 5 年實際年率化淨回報推算，你的基金表現成功跑贏對比基金並額外多賺的金額。")

    # 第二排：本金與複利收益拆解
    p1, p2, p3 = st.columns(3)
    with p1.container(border=True):
        st.metric(
            f"{years}年累計投入純本金",
            f"HK${total_principal:,.0f}",
            f"現有 HK${initial_bal:,.0f} + 新供 HK${total_principal - initial_bal:,.0f}",
            delta_color="off",
            help="完全不計任何投資賺蝕，單純由你現在的結餘加上未來每月僱主與僱員供款累積的總本金。"
        )
    with p2.container(border=True):
        st.metric(
            "你的基金預計複利總收益",
            f"+HK${my_profit:,.0f}",
            f"佔總結餘 {(my_profit / last_row[col_a] * 100):.1f}%" if last_row[col_a] > 0 else "0%",
            help="預計最終總值減去累計投入純本金後，純粹靠「利疊利」滾存出來的投資淨回報。"
        )
    with p3.container(border=True):
        st.metric(
            "對比基金預計複利總收益",
            f"+HK${target_profit:,.0f}",
            f"佔總結餘 {(target_profit / last_row[col_b] * 100):.1f}%" if last_row[col_b] > 0 else "0%",
            help="對比基金預計最終總值減去累計投入純本金後的投資淨回報。"
        )

    st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)

    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(x=df_sim["年數"], y=df_sim[col_b], name=col_b, line=dict(color="#00CC96", width=3)))
    fig1.add_trace(go.Scatter(x=df_sim["年數"], y=df_sim[col_a], name=col_a, fill='tonexty', fillcolor='rgba(239,85,59,0.2)', line=dict(color="#EF553B", width=3)))
    fig1.add_trace(go.Scatter(x=df_sim["年數"], y=df_sim["累計投入本金"], name="累計投入本金", line=dict(color="#636EFA", dash="dash")))
    fig1.update_layout(xaxis_title="年數", yaxis_title="資產總值 (HK$)", hovermode="x unified", legend=dict(orientation="h", y=1.1))
    fig1.update_xaxes(fixedrange=True)
    fig1.update_yaxes(fixedrange=True)
    st.plotly_chart(fig1, use_container_width=True, config={"displayModeBar": False})

    st.divider()
    st.subheader("跨受託人多基金同台複利對比（最多可選5隻）")
    st.caption("💡 可自由挑選全港不同受託人的基金，按各自「過往5年實際年率化淨回報」推演至65歲退休的累積總結餘走勢。")

    # 生成帶受託人前綴的唯一識別標籤，方便搜尋與跨公司選擇
    df_multi = df_funds.copy()
    df_multi["識別標籤"] = df_multi["受託人"] + "｜" + df_multi["基金名稱"] + " (FER " + df_multi["FER(%)"].astype(str) + "%)"
    
    # 預設選中用戶當前基金，加上同類別中排名前 2 的其他受託人基金作為示範
    current_label = f"{selected_trustee}｜{selected_fund_name} (FER {my_fund['FER(%)']}%)"
    peer_labels = df_multi[
        (df_multi["基金類別"] == my_fund["基金類別"]) & (df_multi["受託人"] != selected_trustee)
    ].sort_values("5年年率化回報(%)", ascending=False)["識別標籤"].head(2).tolist()
    default_pk = [current_label] + peer_labels if current_label in df_multi["識別標籤"].values else peer_labels

    chosen_pk_labels = st.multiselect(
        "請選擇要同台對比的多隻基金（支援跨受託人搜尋，上限 5 隻）：",
        options=df_multi["識別標籤"].tolist(),
        default=default_pk[:3],
        max_selections=5
    )

    if len(chosen_pk_labels) < 2:
        st.info("請在上方至少選擇 2 隻基金以進行同台對比。")
    else:
        pk_funds = df_multi[df_multi["識別標籤"].isin(chosen_pk_labels)].copy()
        fig_pk = go.Figure()
        summary_rows = []

        for _, row_f in pk_funds.iterrows():
            f_label = f"{row_f['受託人']} - {row_f['基金名稱']}"
            hist_r = float(row_f["5年年率化回報(%)"])
            # 複用核心複利模擬函數（傳入負 fer 代表直接套用扣費後實際淨回報）
            sim_single = simulate_mpf_growth(
                initial_bal, monthly_pmt, annual_gross_return=0.0,
                fer_a=-hist_r, fer_b=-hist_r, years=years,
                name_a=f_label, name_b="temp"
            )
            col_val = f"{f_label} ({-hist_r}%)"
            fig_pk.add_trace(go.Scatter(
                x=sim_single["年數"],
                y=sim_single[col_val],
                mode="lines",
                name=f"{row_f['受託人']}｜{row_f['基金名稱'][:12]} ({hist_r}%)",
                line=dict(width=3)
            ))
            final_val = sim_single[col_val].iloc[-1]
            summary_rows.append({
                "受託人": row_f["受託人"],
                "成分基金名稱": row_f["基金名稱"],
                "基金類別": row_f["基金類別"],
                "開支比率 FER(%)": row_f["FER(%)"],
                "5年年率化回報(%)": hist_r,
                "風險級別": row_f["風險級別"],
                f"{years}年後預計總值(HK$)": final_val
            })

        # 加入純本金基準線
        fig_pk.add_trace(go.Scatter(
            x=sim_single["年數"], y=sim_single["累計投入本金"],
            mode="lines", name="累計投入純本金",
            line=dict(color="gray", width=2, dash="dash")
        ))
        fig_pk.update_layout(
            xaxis_title="投資年數",
            yaxis_title="預計資產總值 (HK$)",
            hovermode="x unified",
            legend=dict(orientation="h", y=-0.22)
        )
        fig_pk.update_xaxes(fixedrange=True)
        fig_pk.update_yaxes(fixedrange=True)
        st.plotly_chart(fig_pk, use_container_width=True, config={"displayModeBar": False})

        pk_summary_df = pd.DataFrame(summary_rows).sort_values(f"{years}年後預計總值(HK$)", ascending=False)
        st.dataframe(pk_summary_df, use_container_width=True, hide_index=True)

# ================= 分頁 2：一鍵再平衡計算器 =================
with tab2:
    st.subheader("強積金組合一鍵重整計算器")
    st.caption("💡 **什麼是強積金重整？**   當某隻基金大漲導致佔比過高時，透過「建議轉出（減持）漲多的基金 ➔ 建議轉入（增持）落後的基金」，自動實現高賣低買並控制風險")

    st.markdown("<div style='height: 14px;'></div>", unsafe_allow_html=True)
    
    # 1. 新增多選下拉框，讓用戶自由挑選受託人旗下的成分基金
    all_trustee_funds = trustee_funds["基金名稱"].tolist()
    default_selected = all_trustee_funds[:3] if len(all_trustee_funds) >= 3 else all_trustee_funds
    
    st.markdown(f"##### 1. 請從【{selected_trustee}】旗下挑選你目前持有（或計劃配置）的成分基金：")
    selected_portfolio_funds = st.multiselect(
        "選擇成分基金",
        options=all_trustee_funds,
        default=default_selected,
        label_visibility="collapsed",
        help="可同時選擇多隻成分基金，下方表格會自動帶出對應的基金類別與開支比率"
    )

    st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)
    
    if not selected_portfolio_funds:
        st.warning("請在上方下拉框至少選擇一隻成分基金以開始計算。")
    else:
        st.markdown("##### 2. 設定目標比重及輸入現有結餘：")
        
        # 新增：參考配置範本選擇器（協助新手快速設定目標比重）
        preset_strategy = st.radio(
            "參考配置策略範本（可一鍵自動分配目標比重，亦可在下方表格手動微調）：",
            ["自訂平均分配", "進取型", "均衡型", "穩健型"],
            horizontal=True,
            help="進取型：首隻80%/其餘均分20%（適合35歲以下）；均衡型：首隻60%/其餘均分40%（適合35-50歲）； 穩健型：首隻30%/其餘均分70%（適合50歲以上）。 一般理財原則：距離65歲退休年期愈長，承受波動能力愈高，股票型基金比重可較高；臨近退休則應逐步提高債券或保守基金比重以鎖定回報。"
        )
    
        st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
    
        portfolio_base = trustee_funds[trustee_funds["基金名稱"].isin(selected_portfolio_funds)][["基金名稱", "基金類別", "FER(%)"]].copy()
        
        # 確保表格順序與用戶在多選框點選的順序一致（第一隻即為用戶最先選的核心基金）
        portfolio_base["排序"] = portfolio_base["基金名稱"].apply(lambda x: selected_portfolio_funds.index(x))
        portfolio_base = portfolio_base.sort_values("排序").drop(columns=["排序"]).reset_index(drop=True)
        
        n_funds = len(portfolio_base)
        default_amts = [30000] + [10000] * (n_funds - 1) if n_funds > 1 else [initial_bal]
        
        if n_funds == 1:
            default_pcts = [100.0]
        else:
            if "進取型" in preset_strategy:
                first_pct = 80.0
            elif "均衡型" in preset_strategy:
                first_pct = 60.0
            elif "穩健型" in preset_strategy:
                first_pct = 30.0
            else:
                first_pct = round(100.0 / n_funds, 1)
            
            rem_pct = round((100.0 - first_pct) / (n_funds - 1), 1)
            default_pcts = [first_pct] + [rem_pct] * (n_funds - 1)
            default_pcts[-1] = round(100.0 - sum(default_pcts[:-1]), 1)

        portfolio_base["現有金額(HK$)"] = default_amts
        portfolio_base["目標比例(%)"] = default_pcts

        edited_df = st.data_editor(
            portfolio_base,
            use_container_width=True,
            hide_index=True,
            disabled=["基金名稱", "基金類別", "FER(%)"],
            column_config={
                "現有金額(HK$)": st.column_config.NumberColumn("現有結餘 (HK$)", min_value=0, step=1000, required=True, help="輸入你目前在受託人帳戶內該隻基金的實際結餘"),
                "目標比例(%)": st.column_config.NumberColumn("目標比重 (%)", min_value=0.0, max_value=100.0, step=5.0, required=True, help="設定你期望該隻基金佔總組合的百分比（所有基金總和須為 100%）"),
            }
        )

        res_df, total_amt, total_pct = calculate_rebalance(edited_df)

        if total_amt > 0:
            weighted_fer = (res_df["現有金額(HK$)"] * res_df["FER(%)"]).sum() / total_amt
        else:
            weighted_fer = 0.0

        
         # 在「上方輸入表格」與「下方計算結果」之間增加寬裕留白
        st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)

        res_df, total_amt, total_pct = calculate_rebalance(edited_df)

        if total_amt > 0:
            weighted_fer = (res_df["現有金額(HK$)"] * res_df["FER(%)"]).sum() / total_amt
        else:
            weighted_fer = 0.0

        st.markdown("<div style='height: 18px;'></div>", unsafe_allow_html=True)
        # 給兩個核心數據加上透明邊框框框 (border=True)
        c1, c2, c3 = st.columns([1, 1, 1.3])
        with c1.container(border=True):
            st.metric("組合總結餘", f"HK${total_amt:,.0f}")
        with c2.container(border=True):
            st.metric("目前組合加權平均 FER", f"{weighted_fer:.2f}%", help="按各隻基金結餘比例加權計算，數值愈低愈慳管理費")
        with c3:
            if abs(total_pct - 100.0) > 0.01:
                st.error(f"⚠️ 目標比重總和目前為 **{total_pct:.1f}%**，請調整至剛好 **100%**！")
            else:
                st.success("✅ 目標比重總和為 100%，已生成基金轉換指示：")

        # 在「指標卡」與「下方轉換指示表格」之間也加上留白
        st.markdown("<div style='height: 14px;'></div>", unsafe_allow_html=True)

        st.dataframe(
            res_df[["基金名稱", "現有金額(HK$)", "現有比例(%)", "目標比例(%)", "目標金額(HK$)", "操作建議"]],
            use_container_width=True,
            hide_index=True
        )
        
        # 計算「佔該基金轉換百分比 (%)」，方便在宏利 App 直接輸入比例
        export_df = res_df[["基金名稱", "基金類別", "現有金額(HK$)", "現有比例(%)", "目標比例(%)", "目標金額(HK$)", "調整金額(HK$)", "操作建議"]].copy()
        
        def calc_switch_pct(row):
            if row["調整金額(HK$)"] < -100 and row["現有金額(HK$)"] > 0:
                pct = abs(row["調整金額(HK$)"]) / row["現有金額(HK$)"] * 100
                return f"轉出該基金 {pct:.1f}%"
            elif row["調整金額(HK$)"] > 100:
                return f"接收轉入 HK${row['調整金額(HK$)']:,.0f}"
            else:
                return "無需變動"

        export_df["受託人App操作參考"] = export_df.apply(calc_switch_pct, axis=1)

        # 一鍵匯出 CSV 清單按鈕（使用 utf-8-sig 編碼確保手機/電腦 Excel 打開繁體中文絕不亂碼）
        csv_bytes = export_df.to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            label="點此一鍵匯出基金轉換指示清單(CSV)",
            data=csv_bytes,
            file_name=f"MPF_基金轉換指示_{selected_trustee}.csv",
            mime="text/csv",
            use_container_width=True
        )


# ================= 分頁 3：實時環球市場概況與紀律提示 =================
with tab3:
    st.subheader("實時環球市場概況與紀律提示")
    st.caption(
        "結合公開基準指數之52週區間位置、200天移動平均線及你距離65歲退休的年期，提供客觀投資紀律參考，並非短線買賣訊號。",
        help="什麼是「52 週區間位置」？ 簡單來講，就是以過去一年（52週）大市的最高和最低點為尺進行衡量，看今日處於哪個位置：0% 代表貼近一年最低位，100% 代表貼近一年最高位。"
    )

    mkt_data = get_live_market_data()
    if not mkt_data:
        st.warning("⚠️ 暫時未能連接外部市場數據源，請稍後重新整理頁面再試。")
    else:
        # 1. 頂部核心數據卡片（使用專業香港金融用語「52週位置」）
        m_cols = st.columns(len(mkt_data))
        for idx, (m_name, info) in enumerate(mkt_data.items()):
            with m_cols[idx].container(border=True):
                if "VIX" in m_name:
                    vix_status = "波幅平穩" if info["price"] < 20 else ("波幅升溫" if info["price"] < 30 else "劇烈波動")
                    st.metric(m_name, f"{info['price']}", f"{info['chg_pct']:+.2f}%｜{vix_status}", delta_color="inverse")
                else:
                    trend_str = "高於 200 天線" if info["above_ma200"] else "低於 200 天線"
                    val_str = f"{info['price']:,.2f}" if ("ACWI" in m_name or info["price"] < 1000) else f"{info['price']:,.0f}"
                    st.metric(m_name, val_str, f"{info['chg_pct']:+.2f}%｜52週位置 {info['percentile_1y']}% ({trend_str})")

        # 2. 重構半圓形「52週區間儀表盤」
        gauge_targets = [k for k in ["環球股市 (MSCI 基準)", "美股 (標普500)", "港股 (恒生指數)"] if k in mkt_data]
        if gauge_targets:
            g_cols = st.columns(len(gauge_targets))
            for idx, idx_name in enumerate(gauge_targets):
                info = mkt_data[idx_name]
                pct_val = info["percentile_1y"]
                
                bar_color = "#E76F51" if pct_val > 75 else ("#2A9D8F" if pct_val < 25 else "#457B9D")
                
                with g_cols[idx].container(border=True):
                     fig_g = go.Figure(go.Indicator(
                        mode="gauge",
                        value=pct_val,
                        title={"text": f"{idx_name}<br>（52週位置）", "font": {"size": 13, "family": "Arial, sans-serif"}},
                        gauge={
                            "axis": {"range": (0, 100), "tickwidth": 1, "tickfont": {"size": 10}},
                            "bar": {"color": bar_color, "thickness": 0.72},
                            "bgcolor": "rgba(128, 128, 128, 0.08)",
                            "borderwidth": 0,
                            "steps": [
                                {"range": (0, 25), "color": "rgba(42, 157, 143, 0.14)"},
                                {"range": (25, 75), "color": "rgba(69, 123, 157, 0.08)"},
                                {"range": (75, 100), "color": "rgba(231, 111, 81, 0.14)"}
                            ],
                        }
                     ))
                    # 用畫布絕對中心座標 x=0.5 將百分比數字釘死在半圓拱門正中央
                     fig_g.add_annotation(
                        x=0.5, y=0.18,
                        text=f"<b>{pct_val}%</b>",
                        showarrow=False,
                        font=dict(size=24, family="Arial, sans-serif", color=bar_color),
                        xref="paper", yref="paper",
                        xanchor="center", yanchor="middle"
                     )
                     fig_g.update_layout(height=210, margin=dict(l=15, r=15, t=58, b=10))
                     fig_g.update_xaxes(fixedrange=True)
                     fig_g.update_yaxes(fixedrange=True)
                     st.plotly_chart(fig_g, use_container_width=True, config={"displayModeBar": False})


        # 3. 過去1年收市走勢及200天移動平均線
        avail_charts = [k for k in ["環球股市 (MSCI基準)", "美股 (標普500)", "港股 (恒生指數)"] if k in mkt_data and "history" in mkt_data[k]]
        if avail_charts:
            with st.container(border=True):
                st.markdown("#####  查看過去52週收市走勢及200天移動平均線：")
                sel_chart = st.radio("選擇走勢圖表", avail_charts, horizontal=True, label_visibility="collapsed")
                hist_df = mkt_data[sel_chart]["history"].copy()
                hist_df["200天移動平均線"] = hist_df["Close"].rolling(window=200, min_periods=20).mean()

                fig_line = go.Figure()
                fig_line.add_trace(go.Scatter(x=hist_df.index, y=hist_df["Close"], name="每日收市價／點數", line=dict(color="#457B9D", width=2.5)))
                fig_line.add_trace(go.Scatter(x=hist_df.index, y=hist_df["200天移動平均線"], name="200天移動平均線（長線趨勢參考）", line=dict(color="#E76F51", width=2, dash="dash")))
                fig_line.update_layout(height=300, margin=dict(l=10, r=10, t=20, b=10), hovermode="x unified", legend=dict(orientation="h", y=1.12))
                fig_line.update_xaxes(fixedrange=True)
                fig_line.update_yaxes(fixedrange=True)
                st.plotly_chart(fig_line, use_container_width=True, config={"displayModeBar": False})

        # 4. 系統提示 + 應對策略參考表
        vix_val = mkt_data.get("環球波幅 (VIX)", {}).get("price", 15)
        acwi_pct = mkt_data.get("環球股市 (MSCI 基準)", {}).get("percentile_1y", 50)
        sp_pct = mkt_data.get("美股 (標普500)", {}).get("percentile_1y", 50)
        hsi_pct = mkt_data.get("港股 (恒生指數)", {}).get("percentile_1y", 50)

        with st.container(border=True):
            st.markdown("#####  系統客觀紀律提示（根據距65歲退休年期計算）")
            if vix_val >= 28:
                if years <= 5:
                    st.warning(f" **臨近退休波幅提示**：環球波幅指數 (VIX = {vix_val}) 偏高，而你距離 65 歲僅餘 **{years} 年**。建議檢視高風險股票比重，避免臨近提取前承受過大回撤。")
                else:
                    st.info(f" **長線紀律提示**：環球波幅指數 (VIX = {vix_val}) 升溫，但你仍有 **{years} 年** 長線滾存期。MPF 基金轉換需時數日且無即時報價，切忌因短期波動恐慌轉換；每月新供款可繼續發揮平均成本法優勢。")
            elif max(acwi_pct, sp_pct, hsi_pct) >= 85:
                st.info(" **高位重整檢視提示**：有主要市場指數處於52週 **85% 以上相對高位**。若股票基金因大漲導致實際比重超出目標5%以上，可前往「強積金組合一鍵重整」鎖定部分利潤。")
            elif min(acwi_pct, sp_pct, hsi_pct) <= 15:
                st.info(" **低位區間客觀提示**：有主要市場指數目前處於52週 **15%以下的相對低位區間**。長線供款人宜避免在低位盲目將股票基金轉為保守基金「鎖死虧損」，每月定額供款在低位反而能吸納更多基金單位。")
            else:
                st.success(" **市場狀態平穩**：目前主要市場波幅處於常態區間，建議維持既定投資紀律，每半年定期檢視一次組合比重偏離度即可。")

            st.markdown("""

| 52 週區間位置 | 現有結餘紀律參考 | 每月新供款紀律參考 |
| :--- | :--- | :--- |
| **相對低位（< 25%）** | 避免情緒化於低位將股票基金轉入保守基金 | 維持買入股票或混合資產基金，發揮平均成本法吸納單位 |
| **常態區間（25% – 75%）** | 維持原定資產配置比重，無需頻繁轉換 | 按原定目標比重繼續定額供款 |
| **相對高位（> 75%）** | 若股票佔比超標逾5%，可透過組合重整鎖定部分利潤 | 若距離退休不足5年，可逐步提高債券或DIS基金比重 |
""")

        # 5. 統一字體大小的明文註釋卡片（移除導致字體縮小的 code 標籤，全部統一為 14px）
        with st.container(border=True):
            st.markdown("#####  注：指標計算公式與基準代表性說明")
            st.markdown("""
            <div style="font-size: 14px; line-height: 1.8; color: var(--text-color);">
            <ul style="margin: 0; padding-left: 20px;">
                <li style="margin-bottom: 8px;"><b>「52 週區間位置 (%)」是如何計算的？</b><br>
                採用金融市場標準公式：<b>(最新收市價 － 過去 52 週最低點) ÷ (過去 52 週最高點 － 過去 52 週最低點) × 100%</b>。0% 代表處於近一年最低位，100% 代表近一年最高位。<i>（註：此指標僅衡量過去 12 個月的相對價格位置，並非全歷史市盈率估值。）</i></li>
                <li style="margin-bottom: 8px;"><b>為何選用這三個市場基準？</b><br>
                • <b>環球股市 (MSCI 基準)</b>：採用 ACWI（MSCI 全球市場指數 ETF），涵蓋發達及新興市場，對應全港「環球股票基金」及「DIS 核心累積基金」股票部分。<br>
                • <b>美股 (標普500)</b>：採用 S&P 500 指數（GSPC），涵蓋美國 500 大上市公司，對應全港「北美股票基金」。<br>
                • <b>港股 (恒生指數)</b>：採用恒生指數（HSI），作為香港大型藍籌股的核心風向標，對應「香港股票基金」。</li>
                <li><b>基準局限性提醒</b>：恒生指數主要反映香港大型藍籌表現，並未涵蓋全部中小型港股或內地 A 股；個別 MPF 成分基金的實際持倉及基準（如富時強積金香港指數或 MSCI 中國指數）可能與上述大盤指數存在差異。</li>
            </ul>
            </div>
            """, unsafe_allow_html=True)

# ================= 分頁 4：各受託人客觀數據概覽 =================
with tab4:
    st.subheader("全港強積金受託人客觀開支及回報統計")
    st.caption("註：不同受託人旗下的基金種類分佈不同，建議先按「資產大類」篩選後再作客觀數據比較。")

    asset_filter = st.radio(
        "篩選資產大類：",
        ["全部註冊基金", "股票基金", "混合資產基金", "債券及貨幣市場基金"],
        horizontal=True
    )

    stat_df = df_funds.copy()
    if asset_filter == "股票基金":
        stat_df = stat_df[stat_df["基金類別"].str.contains("股票", na=False)]
    elif asset_filter == "混合資產基金":
        stat_df = stat_df[stat_df["基金類別"].str.contains("混合|預設投資", na=False)]
    elif asset_filter == "債券及貨幣市場基金":
        stat_df = stat_df[stat_df["基金類別"].str.contains("債券|貨幣|保守", na=False)]

    # 按受託人分組統計客觀指標
    trustee_summary = stat_df.groupby("受託人").agg(
        基金數量=("基金名稱", "count"),
        平均開支比率_FER=("FER(%)", "mean"),
        最低開支比率=("FER(%)", "min"),
        平均5年年率化回報=("5年年率化回報(%)", "mean")
    ).reset_index().round(2)

    col_chart1, col_chart2 = st.columns(2)
    with col_chart1:
        fig_fer = px.bar(
            trustee_summary.sort_values("平均開支比率_FER", ascending=True),
            x="平均開支比率_FER", y="受託人", orientation="h",
            title="各受託人平均基金開支比率 (FER %) — 由低至高",
            text="平均開支比率_FER", color_discrete_sequence=["#00CC96"]
        )
        fig_fer.update_traces(textposition="outside")
        fig_fer.update_layout(yaxis_title="", xaxis_title="平均 FER (%)")
        fig_fer.update_xaxes(fixedrange=True)
        fig_fer.update_yaxes(fixedrange=True)
        st.plotly_chart(fig_fer, use_container_width=True, config={"displayModeBar": False})

    with col_chart2:
        fig_ret = px.bar(
            trustee_summary.sort_values("平均5年年率化回報", ascending=True),
            x="平均5年年率化回報", y="受託人", orientation="h",
            title="各受託人平均 5 年年率化回報 (%) — 由高至低",
            text="平均5年年率化回報", color_discrete_sequence=["#636EFA"]
        )
        fig_ret.update_traces(textposition="outside")
        fig_ret.update_layout(yaxis_title="", xaxis_title="平均 5 年年率化回報 (%)")
        fig_ret.update_xaxes(fixedrange=True)
        fig_ret.update_yaxes(fixedrange=True)
        st.plotly_chart(fig_ret, use_container_width=True, config={"displayModeBar": False})

    sorted_summary = trustee_summary.sort_values("平均開支比率_FER")
    st.dataframe(
        sorted_summary,
        use_container_width=True,
        hide_index=True,
        height=(len(sorted_summary) * 35 + 38)
    )


    # 全港基金性價比散點圖
    st.divider()
    st.subheader("全港主流受託人基金「回報vs收費」四象限透視")
    
    cat_filter = st.selectbox("篩選基金類別對比（建議只對比同一市場類別）：", ["全部類別"] + df_funds["基金類別"].unique().tolist(), index=1)
    plot_df = df_funds if cat_filter == "全部類別" else df_funds[df_funds["基金類別"] == cat_filter]
    
    # 標記用戶當前選中的基金
    plot_df = plot_df.copy()
    plot_df["狀態"] = plot_df["基金名稱"].apply(lambda x: "⭐ 你目前選的基金" if x == selected_fund_name else "其他受託人基金")

    fig2 = px.scatter(
        plot_df,
        x="FER(%)",
        y="5年年率化回報(%)",
        color="受託人",
        symbol="狀態",
        size=[18 if s == "⭐ 你目前選的基金" else 10 for s in plot_df["狀態"]],
        hover_data=["基金名稱", "基金類別", "風險級別"],
        text="受託人"
    )
    
    # 加入平均線劃分四象限
    avg_fer = plot_df["FER(%)"].mean()
    avg_ret = plot_df["5年年率化回報(%)"].mean()
    fig2.add_vline(x=avg_fer, line_dash="dash", line_color="gray", annotation_text=f"平均收費 {avg_fer:.2f}%")
    fig2.add_hline(y=avg_ret, line_dash="dash", line_color="gray", annotation_text=f"平均回報 {avg_ret:.2f}%")
    fig2.update_traces(textposition='top center')
    fig2.update_layout(height=500)
    
    st.caption("💡 **看圖秘訣**：**左上角**（低開支 + 高回報）表現較具競爭力；**右下角**（高開支 + 低回報）則反映開支較高但回報落後。")
    fig2.update_xaxes(fixedrange=True)
    fig2.update_yaxes(fixedrange=True)
    st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})
    st.dataframe(plot_df.drop(columns=["狀態"]).sort_values("5年年率化回報(%)", ascending=False), use_container_width=True, hide_index=True)
    
# ================= 分頁 5：MPF 實戰百科與操作指南 =================
with tab5:
    st.markdown("#### 香港強積金 (MPF) 指引與操作指南——看懂數據背後的規則")
    st.caption("整理自香港積金局(MPFA)公開指引，助你更好地了解如何管理個人強積金戶口。")

    # 注入專屬卡片懸停發光與對稱留白 CSS
    st.html("""
    <style>
        .mpf-card {
            background-color: var(--secondary-background-color);
            border: 1px solid rgba(128, 128, 128, 0.25);
            border-radius: 12px;
            padding: 20px 22px 22px 22px;
            margin-bottom: 18px;
            transition: all 0.25s ease;
        }
        .mpf-card:hover {
            border-color: #EF553B;
            transform: translateY(-4px);
            box-shadow: 0 10px 24px rgba(239, 85, 59, 0.16), 0 4px 10px rgba(0, 0, 0, 0.08);
        }
        .mpf-card-title {
            font-size: 17px !important;
            font-weight: 700 !important;
            color: var(--text-color) !important;
            margin-bottom: 12px !important;
            display: flex;
            align-items: center;
            gap: 6px;
        }
        .mpf-card-body, .mpf-card-body li {
            font-size: 14px !important;
            line-height: 1.75 !important;
            color: var(--text-color) !important;
            opacity: 0.88;
        }

        .mpf-card-body ul {
            margin: 0;
            padding-left: 18px;
        }
        .mpf-card-body li {
            margin-bottom: 6px;
        }
        .mpf-card-body li:last-child {
            margin-bottom: 0;
        }
    </style>
    """)

    col_edu1, col_edu2 = st.columns(2, gap="medium")
    with col_edu1:
        st.html("""
        <div class="mpf-card">
            <div class="mpf-card-title">(1) 什麼是基金開支比率 (FER)？</div>
            <div class="mpf-card-body">
                <ul>
                    <li><b>白話解釋</b>：受託人每年從資產中扣除的總管理費與行政開支百分比。</li>
                    <li><b>扣費方式</b>：每日按比例在基金單位價格中自動扣除，官方公佈的回報率已反映扣費後表現。</li>
                    <li><b>長線影響</b>：收費每年確定扣除，20–30年複利下1%費率差距可令退休金相差數十萬港元。</li>
                </ul>
            </div>
        </div>

        <div class="mpf-card">
            <div class="mpf-card-title">(2) 什麼是「預設投資策略 (DIS / 懶人基金)」？</div>
            <div class="mpf-card-body">
                <ul>
                    <li><b>法例上限</b>：積金局規定所有受託人必須提供DIS，總收費上限為 <b>0.95%</b>（管理費0.75% + 實付開支0.2%）。</li>
                    <li><b>自動降風險</b>：50 歲前100%投資於「核心累積基金」（約60%股/40%債）；50歲起每年自動調高「65歲後基金」比例以鎖定回報。</li>
                </ul>
            </div>
        </div>

        <div class="mpf-card">
            <div class="mpf-card-title">(3) 數據表裡的「風險級別 (1至7級)」怎麼看？</div>
            <div class="mpf-card-body">
                <ul>
                    <li><b>波動率指標</b>：積金局規定所有基金按過去 3 年價格波幅劃分為 <b>1級（最低風險）至7級（最高風險）</b>。</li>
                    <li><b>常見分佈</b>：保守基金通常約1級；環球債券約3級；DIS核心累積基金為4級；北美或港股基金多為6級。</li>
                    <li><b>注意</b>：級別只反映價格波動幅度，高風險不等於保證高回報。</li>
                </ul>
            </div>
        </div>

        <div class="mpf-card">
            <div class="mpf-card-title">(4) 五大主流MPF基金類別特性速覽</div>
            <div class="mpf-card-body">
                <ul>
                    <li><b>股票基金</b>：長線潛在回報最高但波幅大，適合距離65歲退休仍有10年以上的人士。</li>
                    <li><b>混合資產基金</b>：同時持有股票與債券（如80/20或60/40），自動分散單一市場風險。</li>
                    <li><b>債券及保守基金</b>：波幅極低、側重保本與抗通脹，適合臨近退休人士鎖定累積結餘。</li>
                </ul>
            </div>
        </div>
        """)

    with col_edu2:
        st.html("""
        <div class="mpf-card">
            <div class="mpf-card-title">(5) 發現受託人收費太貴，可以隨時轉走嗎？</div>
            <div class="mpf-card-body">
                <ul>
                    <li><b>MPF 半自由行（僱員自選安排）</b>：每年可將現職戶口中<b>「僱員強制性供款」</b>結餘一筆過轉至其他受託人（限一次）；<b>僱主供款</b>在職期間不可轉走。</li>
                    <li><b>個人帳戶（舊公司戶口）</b>：轉工後的舊帳戶（僱主及僱員部分）100%隨時可自由整合至低收費受託人。</li>
                    <li><b>內部基金轉換</b>：若不轉受託人，可隨時在現有受託人App免費轉換至旗下低收費基金。</li>
                </ul>
            </div>
        </div>

        <div class="mpf-card">
            <div class="mpf-card-title">(6) 忘記舊公司MPF放在哪？如何一鍵整合？</div>
            <div class="mpf-card-body">
                <ul>
                    <li><b>積金易平台 (eMPF)</b>：現已全面運作，登入「積金易」手機App即可一站式查閱名下所有受託人的強積金帳戶與結餘。</li>
                    <li><b>整合好處</b>：把散落多間受託人的「個人帳戶」合併至單一低收費受託人，方便管理之餘亦更容易計算整體組合比重。</li>
                </ul>
            </div>
        </div>

        <div class="mpf-card">
            <div class="mpf-card-title">(7) 什麼時候應該做「組合重整 (Rebalance)」？</div>
            <div class="mpf-card-body">
                <ul>
                    <li><b>定期檢視法</b>：建議<b>每半年或每年</b>檢視一次（切忌每日頻繁短炒，因基金轉換通常需時數個工作天且無即時報價）。</li>
                    <li><b>偏離觸發法</b>：當某隻基金因大漲或大跌導致實際比重偏離目標超過<b>5%–10%</b>時，即可使用本工具第3分頁計算轉換指示。</li>
                </ul>
            </div>
        </div>

        <div class="mpf-card">
            <div class="mpf-card-title">(8) 供款上限、扣稅優惠與提取年齡速查</div>
            <div class="mpf-card-body">
                <ul>
                    <li><b>強制性供款</b>：僱主與僱員各供入息 <b>5%</b>；月入HK$30,000或以上，雙方各自上限為 <b>HK$1,500</b>（合共每月 HK$3,000）。</li>
                    <li><b>可扣稅自願性供款 (TVC)</b>：每年最高 <b>HK$60,000</b> 薪俸稅扣稅額（與合資格延期年金共享上限）。</li>
                    <li><b>提取年齡</b>：一般須年滿 <b>65歲</b>（年滿60歲並聲明永久終止受僱亦可申請提早提取）。</li>
                </ul>
            </div>
        </div>
        """)

# 網頁最底部：標準合規免責聲明
st.divider()
st.caption(" **免責聲明**：本工具所有基礎數據均整理自香港積金局（MPFA）強積金基金平台之公開資料，僅供個人數據分析、計算模擬及教育參考用途，並不構成任何強積金計劃或成分基金之要約、招攬或受規管投資建議。過往表現並不代表將來回報，作出任何強積金投資或轉換決定前，請參閱相關強積金計劃說明書並按個人風險承受能力作獨立判斷。")

