import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def trendline(ev,oil):
    st.subheader("油價與 EV 銷量分析、IEA 情境")

    # ── 準備資料 ──────────────────────────────
    from sklearn.linear_model import LinearRegression
    import numpy as np

    # 油價年均
    oil_yearly = oil.copy()  # 已在 load_data() 裡處理好

    # EV 全球歷史銷售
    ev_world = ev[
        (ev["parameter"] == "EV sales") &
        (ev["region_country"] == "World") &
        (ev["mode"] == "Cars") &
        (ev["category"] == "Historical") &
        (ev["powertrain"].isin(["BEV", "PHEV"]))
        ].groupby("year")["value"].sum().reset_index()
    ev_world.columns = ["year", "ev_sales"]

    # 合併
    df_reg = pd.merge(oil_yearly, ev_world, on="year")

    # ── 油價迴歸 ──────────────────────────────
    X_oil = df_reg[["brent"]]
    y = df_reg["ev_sales"]
    model_oil = LinearRegression().fit(X_oil, y)
    r2_oil = model_oil.score(X_oil, y)

    st.metric("油價線性迴歸 R²", f"{r2_oil:.4f}")
    st.info("年均油價與年銷量之間看不出明顯的線性關係。"
            "樣本只有 15 年，且未控制政策、車價等因素，不能據此認定油價沒有影響。")

    # ── 圖一：油價迴歸散佈圖 ──────────────────
    st.markdown("#### 圖1：油價 vs EV 銷售（線性迴歸）")
    x_line = np.linspace(df_reg["brent"].min(), df_reg["brent"].max(), 100)
    y_line = model_oil.predict(pd.DataFrame({"brent": x_line}))
    fig_reg = go.Figure()

    # 散佈點
    fig_reg.add_trace(go.Scatter(
        x=df_reg["brent"],
        y=df_reg["ev_sales"] / 1e6,
        mode="markers+text",
        text=df_reg["year"].astype(str),
        textposition="top center",
        marker=dict(color="#1D9E75", size=10),
        name="實際數據"
    ))

    # 迴歸線
    fig_reg.add_trace(go.Scatter(
        x=x_line,
        y=y_line / 1e6,
        mode="lines",
        line=dict(color="#E24B4A", dash="dash", width=2),
        name=f"迴歸線（R²={r2_oil:.3f}）"
    ))

    fig_reg.update_layout(
        xaxis_title="布蘭特原油年均價（USD/桶）",
        yaxis_title="EV 銷售量（百萬輛）",
        legend=dict(x=0, y=1)
    )
    st.plotly_chart(fig_reg, width="stretch")

    # ── 圖二：歷史值 + IEA 情境（不自行外推）──────
    st.markdown("#### 圖2：歷史銷量與 IEA 情境預測")
    proj = ev[
        (ev["parameter"] == "EV sales") & (ev["region_country"] == "World")
        & (ev["mode"] == "Cars") & (ev["powertrain"].isin(["BEV", "PHEV"]))
        & (ev["category"].str.startswith("Projection")) & (ev["year"] > 2024)
    ].groupby(["category", "year"])["value"].sum().reset_index()

    fig_trend = go.Figure()
    fig_trend.add_trace(go.Scatter(
        x=df_reg["year"], y=df_reg["ev_sales"] / 1e6,
        mode="lines+markers", line=dict(color="#1D9E75", width=3), name="歷史實際值"))
    for name, group in proj.groupby("category"):
        fig_trend.add_trace(go.Scatter(
            x=group["year"], y=group["value"] / 1e6, mode="markers",
            marker=dict(size=12, symbol="diamond"), name=f"IEA {name}"))
    fig_trend.update_layout(xaxis_title="年份", yaxis_title="EV 銷售量（百萬輛）",
                            legend=dict(x=0, y=1))
    st.plotly_chart(fig_trend, width="stretch")
    st.caption("情境預測是在特定政策假設下的推估，不是保證值。")

    with st.expander("R² 是什麼？"):
        st.markdown("R² 表示迴歸直線能解釋多少資料變化，越接近 1 代表越貼近直線；"
                    "它不代表因果關係。")
