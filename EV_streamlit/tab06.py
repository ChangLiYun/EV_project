import streamlit as st

def charger_gap(ev):
    st.subheader("中國 2030 年公共充電樁需求試算")
    china = ev[ev["region_country"] == "China"]

    # 2030 年汽車電動車保有量（BEV + PHEV，STEPS 情境）
    stock = china[(china["parameter"] == "EV stock") & (china["mode"] == "Cars")
                  & (china["powertrain"].isin(["BEV", "PHEV"]))
                  & (china["category"] == "Projection-STEPS")
                  & (china["year"] == 2030)]["value"].sum()

    # 公共充電樁（快充 + 慢充）
    points = china[china["parameter"] == "EV charging points"]
    base = points[(points["category"] == "Projection-STEPS") & (points["year"] == 2030)]["value"].sum()

    ratio = st.slider("目標車樁比（幾輛車共用 1 座公共樁）", 5, 15, 5)
    need = stock / ratio
    gap = max(need - base, 0)

    c1, c2, c3 = st.columns(3)
    c1.metric("需要的公共樁", f"{need / 1e4:,.0f} 萬座")
    c2.metric("IEA 情境樁數", f"{base / 1e4:,.0f} 萬座")
    c3.metric("缺口", f"{gap / 1e4:,.0f} 萬座")
    st.caption("缺口 = 保有量 ÷ 車樁比 − IEA STEPS 情境的公共樁數。車樁比為假設值；未計入私人充電樁。")
