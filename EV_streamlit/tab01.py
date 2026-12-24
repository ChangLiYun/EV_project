# tab01.py
import streamlit as st
import plotly.express as px

def render_market_overview(ev, sales):
    st.subheader("全球EV銷售趨勢（2010–2024）")

    # KPI 一律由資料計算，避免與圖表不一致
    world = ev[(ev["region_country"] == "World") & (ev["mode"] == "Cars")
               & (ev["category"] == "Historical")]
    total = sales.set_index("year")["value"]
    share = world[world["parameter"] == "EV sales share"].groupby("year")["value"].max()
    bev = world[(world["parameter"] == "EV sales") & (world["powertrain"] == "BEV")
                ].groupby("year")["value"].sum()
    bev_pct = bev / total * 100

    col1, col2, col3 = st.columns(3)
    col1.metric("2024全球銷售量", f"{total[2024] / 1e4:,.0f}萬輛",
                f"{(total[2024] / total[2023] - 1) * 100:+.0f}%")
    col2.metric("全球滲透率", f"{share[2024]:.0f}%", f"{share[2024] - share[2023]:+.0f}pp")
    col3.metric("2024 BEV佔比", f"{bev_pct[2024]:.0f}%", f"{bev_pct[2024] - bev_pct[2023]:+.0f}pp")

    fig = px.bar(sales, x="year", y="value",
                 labels={"year": "年份", "value": "銷售量（輛）"},
                 color_discrete_sequence=["#00B4D8"])
    st.plotly_chart(fig, width="stretch")
    st.markdown("**觀察**：2021年起全球EV銷量明顯加速成長。")
