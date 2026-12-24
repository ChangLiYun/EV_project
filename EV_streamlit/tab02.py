import streamlit as st
import plotly.graph_objects as go

def oil_vs_EVsales (sales, oil):
    st.subheader("布蘭特原油價格 vs 全球EV銷售量")

    merged = sales.merge(oil, on="year")
    fig2 = go.Figure()
    fig2.add_trace(go.Bar(
        x=merged["year"], y=merged["brent"],
        name="布蘭特油價（USD/桶）",
        marker_color="#EF9F27"
    ))
    fig2.add_trace(go.Scatter(
        x=merged["year"], y=merged["value"],
        name="EV銷售量（輛）",
        yaxis="y2", line=dict(color="#1D9E75", width=3)
    ))
    fig2.update_layout(
        yaxis=dict(title="油價（USD/桶）"),
        yaxis2=dict(title="EV銷售量", overlaying="y", side="right"),
        legend=dict(x=0, y=1.1, orientation="h")
    )
    st.plotly_chart(fig2, width="stretch")

    st.markdown("**觀察**：")
    y = merged.set_index("year")
    col_a, col_b = st.columns(2)
    with col_a:
        with st.expander("2014–2016 油價下跌，EV銷量仍成長"):
            st.write("同期油價大跌，EV銷量仍增加，可見低油價並未讓成長停止。"
                     "背後原因（例如政策補貼）需另外驗證。")
            st.metric("2016 布蘭特年均價", f"{y.loc[2016, 'brent']:.0f}美元/桶",
                      f"{(y.loc[2016, 'brent'] / y.loc[2014, 'brent'] - 1) * 100:+.0f}%（較2014）")
            st.metric("2016 EV銷量", f"{y.loc[2016, 'value'] / 1e4:.0f}萬輛",
                      f"{(y.loc[2016, 'value'] / y.loc[2014, 'value'] - 1) * 100:+.0f}%（較2014）")
    with col_b:
        with st.expander("2022 高油價與EV成長同時出現"):
            st.write("2022年俄烏戰爭期間油價上漲，EV銷量也大幅增加。"
                     "兩者同時發生，不代表可以確認因果關係。")
            st.metric("2022 布蘭特年均價", f"{y.loc[2022, 'brent']:.0f}美元/桶")
            st.metric("2022 EV銷量", f"{y.loc[2022, 'value'] / 1e4:,.0f}萬輛",
                      f"{(y.loc[2022, 'value'] / y.loc[2021, 'value'] - 1) * 100:+.0f}%")
