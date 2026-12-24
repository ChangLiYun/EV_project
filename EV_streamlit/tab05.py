import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def energy_dependency():
    st.subheader("能源進口依賴度 vs EV 滲透率（2024）")

    geo_data = pd.DataFrame({
        "國家": ["挪威", "美國", "中國", "英國", "瑞典", "丹麥", "芬蘭",
                 "法國", "德國", "荷蘭", "比利時", "奧地利", "葡萄牙",
                 "以色列", "日本", "韓國", "義大利", "西班牙", "印度"],
        "能源進口依賴度": [-741, -8, 18, 36, -64, -10, -35, 49, 61, 99,
                           87, 64, 73, 87, 90, 85, 84, 73, 44],
        "EV滲透率": [92, 10, 48, 28, 58, 56, 50, 24, 19, 48,
                     43, 24, 33, 21, 3, 9, 4, 5, 2],
        "地區": ["北歐", "北美", "亞洲", "歐洲", "北歐", "北歐", "北歐",
                 "歐洲", "歐洲", "歐洲", "歐洲", "歐洲", "歐洲",
                 "中東", "亞洲", "亞洲", "歐洲", "歐洲", "亞洲"],
        "主要動機": [
            "氣候生存威脅", "產業競爭力", "能源安全+工業戰略",
            "工業競爭+氣候", "氣候生存威脅", "氣候生存威脅", "氣候生存威脅",
            "氣候+工業競爭", "能源主權+工業競爭", "氣候+工業競爭",
            "氣候+工業競爭", "氣候+工業競爭", "氣候+工業競爭",
            "能源孤島生存", "能源安全", "能源安全",
            "氣候+工業競爭", "氣候+工業競爭", "能源安全"
        ]
    })

    color_map = {
        "北歐": "#1D9E75",
        "歐洲": "#185FA5",
        "亞洲": "#EF9F27",
        "北美": "#E24B4A",
        "中東": "#7F77DD"
    }

    fig_scatter = px.scatter(
        geo_data,
        x="能源進口依賴度",
        y="EV滲透率",
        color="地區",
        color_discrete_map=color_map,
        text="國家",
        hover_data=["主要動機"],
        labels={
            "能源進口依賴度": "能源淨進口依賴度（%，負值=能源出口國）",
            "EV滲透率": "EV 銷售滲透率 2024（%）"
        },
        size_max=15
    )
    fig_scatter.update_traces(textposition="top center", marker=dict(size=10))
    fig_scatter.add_vline(x=0, line_dash="dash", line_color="gray",
                          annotation_text="← 能源出口國 | 能源進口國 →")
    fig_scatter.add_hline(y=22, line_dash="dot", line_color="gray",
                          annotation_text="全球平均 22%")
    st.plotly_chart(fig_scatter, width="stretch")

    st.info("""
**資料來源**：能源進口依賴度：World Bank / TheGlobalEconomy.com（2022–2023）；EV 滲透率：IEA Global EV Data Explorer 2025

**觀察**
- 挪威是能源出口國，EV 滲透率卻最高，可見能源進口壓力不是唯一因素。
- 日本、韓國能源進口依賴度高，EV 滲透率仍低。
- 推測政策、價格與產業結構有影響，但本圖沒有納入這些變數，尚待驗證。
""")
