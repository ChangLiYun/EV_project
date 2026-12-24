from pathlib import Path
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from tab01 import render_market_overview
from tab02 import oil_vs_EVsales
from tab03 import Policy_timeline
from tab04 import trendline
from tab05 import energy_dependency
from tab06 import charger_gap

# # 全球歷史銷售量
#標題
st.set_page_config(page_title="全球EV市場分析", layout="wide")

DATA = Path(__file__).parent / "data"

@st.cache_data
def load_data():
    ev = pd.read_excel(DATA / "EVDataExplorer2025.xlsx", sheet_name="GEVO_EV_2025")
    oil = pd.read_excel(DATA / "2010_2026國際原油價格.xlsx")
    oil["日期"] = pd.to_datetime(oil["日期"])
    oil["year"] = oil["日期"].dt.year
    # 只取到 2024 年，與 EV 歷史資料一致
    oil_yearly = oil[oil["year"] <= 2024].groupby("year")["北海布蘭特"].mean().round(2).reset_index()
    oil_yearly.columns = ["year", "brent"]
    policy = pd.read_excel(DATA / "EV關鍵政策時間軸.xlsx")
    return ev, oil_yearly, policy

ev, oil, policy = load_data()

@st.cache_data
def get_world_sales(_ev):
    return _ev[
        (_ev["parameter"] == "EV sales") &
        (_ev["category"] == "Historical") &
        (_ev["region_country"] == "World") &
        (_ev["mode"] == "Cars") &
        (_ev["powertrain"].isin(["BEV", "PHEV"]))
    ].groupby("year")["value"].sum().reset_index()

sales = get_world_sales(ev)

# ── 頁首 ──────────────────────────────────────
st.title("能源價格與地緣政治對電動車市場發展之影響分析")
st.caption("資料來源：IEA Global EV Data Explorer 2025 ｜ 台灣能源署國際原油價格")
st.success(f"資料載入成功！EV資料共 {len(ev):,} 筆，油價資料共 {len(oil)} 年") #绿色的“成功”提示框，通常用于向用户反馈操作成功的消息。

# ── 分頁 ──────────────────────────────────────
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "市場總覽",
    "油價與EV關係",
    "政策時間軸",
    "趨勢預測",
    "能源依賴度",
    "充電樁試算"
])

# ── Tab1：市場總覽 ─────────────────────────────
with tab1:
    render_market_overview(ev, sales)

# ── Tab2：油價與EV關係 ─────────────────────────
with tab2:
    oil_vs_EVsales(sales, oil)

# ── Tab3：政策時間軸 ───────────────────────────
with tab3:
    Policy_timeline(policy)

# ── Tab4：趨勢預測 & 迴歸分析 ─────────────────
with tab4:
   trendline(ev, oil)
    
with tab5:
    energy_dependency()


with tab6:
    charger_gap(ev)
