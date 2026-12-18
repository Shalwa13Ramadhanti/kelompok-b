#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# Aplikasi Streamlit Interaktif - Analisis Nilai Tukar / Kurs Transaksi BI (ELA6105)
# Kelompok B
# Distributed under terms of the MIT license.
<<<<<<< HEAD
=======

import base64
import mimetypes
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
import os
import io
import base64
import mimetypes
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================
st.set_page_config(
    page_title="Nilai Tukar / Kurs Transaksi BI | Kelompok B",
    page_icon="💱",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==========================================
# 2. CUSTOM CSS & FRESH GRADIENT THEME
# ==========================================
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&display=swap');
html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
    color: #ffffff;
}
.stApp {
    background: linear-gradient(135deg, #0b132b 0%, #0f2027 35%, #114b5f 70%, #028090 100%);
    background-attachment: fixed;
    color: #ffffff;
}
[data-testid="stSidebar"] {
    background: rgba(11, 19, 43, 0.78) !important;
    backdrop-filter: blur(18px) !important;
    -webkit-backdrop-filter: blur(18px) !important;
    border-right: 1px solid rgba(56, 239, 125, 0.25);
    box-shadow: 6px 0 30px rgba(0, 0, 0, 0.45);
}
[data-testid="stSidebar"] * {
    color: #ffffff !important;
}
.hero-box {
    background: linear-gradient(135deg, rgba(17, 153, 142, 0.28) 0%, rgba(56, 239, 125, 0.14) 50%, rgba(0, 210, 255, 0.22) 100%);
    border: 1px solid rgba(255, 255, 255, 0.24);
    border-radius: 24px;
    padding: 2.2rem 2.5rem;
    margin-bottom: 1.8rem;
    backdrop-filter: blur(16px);
<<<<<<< HEAD
    box-shadow:
        0 20px 40px rgba(0, 0, 0, 0.35),
        inset 0 1px 0 rgba(255, 255, 255, 0.4),
        0 0 30px rgba(56, 239, 125, 0.15);
    transition: transform 0.35s ease, box-shadow 0.35s ease;
}
.hero-box:hover {
    transform: translateY(-3px);
    box-shadow:
        0 28px 50px rgba(0, 0, 0, 0.45),
        0 0 40px rgba(0, 210, 255, 0.3);
=======
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.4);
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
}
.hero-badge {
    display: inline-block;
    padding: 6px 14px;
    border-radius: 50px;
    background: linear-gradient(90deg, #00f5a0, #00d9f5);
    color: #06283d !important;
    font-weight: 800;
    font-size: 0.78rem;
    letter-spacing: 1.2px;
    text-transform: uppercase;
    margin-bottom: 0.8rem;
}
.hero-title {
    font-size: 2.4rem;
    font-weight: 800;
    margin: 0;
    background: linear-gradient(90deg, #ffffff 0%, #a5f3fc 50%, #6ee7b7 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1.15;
}
.hero-subtitle {
    color: #ffffff;
    font-size: 1.05rem;
    margin-top: 0.6rem;
    margin-bottom: 0;
}
.metric-card {
    background: linear-gradient(145deg, rgba(255, 255, 255, 0.13), rgba(255, 255, 255, 0.05));
    border: 1px solid rgba(255, 255, 255, 0.2);
    border-radius: 20px;
    padding: 1.4rem 1.5rem;
    backdrop-filter: blur(12px);
    box-shadow: 0 12px 24px rgba(0, 0, 0, 0.3);
    height: 100%;
}
<<<<<<< HEAD
.metric-card:hover {
    transform: translateY(-6px) scale(1.015);
    border-color: rgba(0, 245, 160, 0.6);
    box-shadow:
        0 22px 35px rgba(0, 0, 0, 0.45),
        0 0 22px rgba(0, 245, 160, 0.25);
}
=======

>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
.card-label {
    font-size: 0.82rem;
    font-weight: 700;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    text-transform: uppercase;
    letter-spacing: 0.8px;
}
.card-value {
    font-size: 1.95rem;
    font-weight: 800;
    margin: 0.35rem 0;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}
.card-delta {
    font-size: 0.85rem;
    font-weight: 600;
    padding: 3px 10px;
    border-radius: 12px;
    display: inline-block;
}
.delta-up { background: rgba(251, 113, 133, 0.25); color: #ffffff; }
.delta-stable { background: rgba(56, 239, 125, 0.25); color: #ffffff; }
.delta-down { background: rgba(56, 189, 248, 0.25); color: #ffffff; }
<<<<<<< HEAD
/* Kotak Berputar di Sidebar */
=======

.glass-panel {
    background: rgba(255, 255, 255, 0.07);
    border: 1px solid rgba(255, 255, 255, 0.16);
    border-radius: 20px;
    padding: 1.5rem;
    backdrop-filter: blur(12px);
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.25);
    margin-bottom: 1.2rem;
    color: #ffffff;
}

>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
.cube-scene {
    width: 90px;
    height: 90px;
    perspective: 400px;
    margin: 14px auto 18px auto;
}
.cube {
    width: 100%;
    height: 100%;
    position: relative;
    transform-style: preserve-3d;
    animation: spinCube 9s infinite linear;
}
.cube-face {
    position: absolute;
    width: 90px;
    height: 90px;
    background: linear-gradient(135deg, rgba(0, 245, 160, 0.35), rgba(0, 217, 245, 0.35));
    border: 1.5px solid rgba(255, 255, 255, 0.65);
    border-radius: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 800;
    font-size: 0.85rem;
    color: #ffffff !important;
}
.front { transform: rotateY(0deg) translateZ(45px); }
.back { transform: rotateY(180deg) translateZ(45px); }
.right { transform: rotateY(90deg) translateZ(45px); }
.left { transform: rotateY(-90deg) translateZ(45px); }
.top { transform: rotateX(90deg) translateZ(45px); }
.bottom { transform: rotateX(-90deg) translateZ(45px); }
@keyframes spinCube {
    0% { transform: rotateX(0deg) rotateY(0deg); }
    100% { transform: rotateX(360deg) rotateY(360deg); }
}
<<<<<<< HEAD
.glass-panel {
    background: rgba(255, 255, 255, 0.07);
    border: 1px solid rgba(255, 255, 255, 0.16);
    border-radius: 20px;
    padding: 1.5rem;
    backdrop-filter: blur(12px);
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.25);
    margin-bottom: 1.2rem;
    color: #ffffff;
}
/* Paksa semua label, radio, selectbox, multiselect, dan number input berwarna putih */
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] *,
div[data-testid="stRadio"] label,
div[data-testid="stRadio"] label *,
div[data-testid="stNumberInput"] label,
div[data-testid="stNumberInput"] label *,
div[data-testid="stSelectbox"] label,
div[data-testid="stSelectbox"] label *,
div[data-testid="stMultiSelect"] label,
div[data-testid="stMultiSelect"] label * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    opacity: 1 !important;
}
/* Paksa teks st.metric menjadi putih */
[data-testid="stMetric"],
[data-testid="stMetric"] > div,
[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] *,
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] *,
[data-testid="stMetricDelta"],
[data-testid="stMetricDelta"] *,
div[data-testid="stMetric"],
div[data-testid="stMetric"] * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    opacity: 1 !important;
}
[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(255, 255, 255, 0.13), rgba(255, 255, 255, 0.05));
    border: 1px solid rgba(255, 255, 255, 0.22);
    border-radius: 18px;
    padding: 1rem 1.2rem;
    backdrop-filter: blur(12px);
}
div[data-testid="stSelectbox"] [data-baseweb="select"] > div,
div[data-testid="stMultiSelect"] [data-baseweb="select"] > div {
    background-color: rgba(15, 23, 42, 0.9) !important;
    color: #ffffff !important;
    border-color: rgba(125, 211, 252, 0.5) !important;
}
div[data-testid="stSelectbox"] [data-baseweb="select"] span,
div[data-testid="stSelectbox"] [data-baseweb="select"] div,
div[data-testid="stSelectbox"] svg,
div[data-testid="stMultiSelect"] [data-baseweb="select"] span,
div[data-testid="stMultiSelect"] [data-baseweb="select"] div,
div[data-testid="stMultiSelect"] svg {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    fill: #ffffff !important;
}
div[data-testid="stNumberInput"] [data-baseweb="input"],
div[data-testid="stNumberInput"] [data-baseweb="base-input"] {
    background-color: rgba(15, 23, 42, 0.92) !important;
    border: 1px solid rgba(125, 211, 252, 0.55) !important;
}
div[data-testid="stNumberInput"] input {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    background-color: transparent !important;
    font-weight: 600 !important;
}
div[data-testid="stNumberInput"] button {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    background-color: rgba(255, 255, 255, 0.16) !important;
}
=======

>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
footer { visibility: hidden; }
</style>
""",
    unsafe_allow_html=True,
)


# ==========================================
# 3. LOAD DATA KURS TRANSAKSI BI (bi.csv)
# ==========================================
@st.cache_data
def load_bi_exchange_data(csv_path="bi.csv"):
    base_dir = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
    candidates = [
        csv_path,
        os.path.join(base_dir, "bi.csv"),
        os.path.join(os.getcwd(), "bi.csv"),
    ]
    found_path = next((p for p in candidates if p and os.path.exists(p)), None)
    if not found_path:
        return pd.DataFrame()

    raw = pd.read_csv(found_path)
    raw["date_dt"] = pd.to_datetime(raw["date"], errors="coerce")
    raw["value"] = pd.to_numeric(raw["value"], errors="coerce")
    raw = raw.dropna(subset=["date_dt", "base", "quote", "type", "value"])

    piv = raw.pivot_table(
        index=["date", "date_dt", "base", "quote"],
        columns="type",
        values="value",
        aggfunc="first",
    ).reset_index()
    if "buy" not in piv.columns or "sell" not in piv.columns:
        return pd.DataFrame()

    piv = piv.dropna(subset=["buy", "sell"]).copy()
    piv["mid"] = (piv["buy"] + piv["sell"]) / 2.0
    piv["spread"] = piv["sell"] - piv["buy"]
    piv["spread_pct"] = np.where(piv["mid"] > 0, (piv["spread"] / piv["mid"]) * 100.0, 0.0)
    piv["tahun"] = piv["date_dt"].dt.year
    piv = piv.sort_values(["base", "date_dt"]).reset_index(drop=True)
    piv["daily_return_pct"] = piv.groupby("base")["mid"].pct_change() * 100.0
    return piv


bi_df = load_bi_exchange_data("bi.csv")


# ==========================================
<<<<<<< HEAD
# 4. SIDEBAR BRANDING DENGAN KOTAK BERPUTAR
# ==========================================
with st.sidebar:
    st.markdown(
        """
<div class="cube-scene">
  <div class="cube">
    <div class="cube-face front">Kurs BI</div>
    <div class="cube-face back">IDR</div>
    <div class="cube-face right">Buy/Sell</div>
    <div class="cube-face left">Kel. B</div>
    <div class="cube-face top">ELA6105</div>
    <div class="cube-face bottom">Valas</div>
  </div>
</div>
<div style="text-align:center; margin-bottom: 15px;">
  <h3 style="margin:0; font-weight:800; background: linear-gradient(90deg, #00f5a0, #00d9f5); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Kelompok B</h3>
  <p style="font-size:0.82rem; color:#ffffff; margin:4px 0 0 0;">Nilai Tukar / Kurs Transaksi • ELA6105</p>
</div>
""",
        unsafe_allow_html=True,
    )


# ==========================================
# 5. HALAMAN 1: HOME
=======
# 4. HALAMAN 1: HOME
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
# ==========================================
def page_home():
    st.markdown(
        """
<<<<<<< HEAD
<div class="hero-box">
  <span class="hero-badge">Nilai Tukar / Kurs Transaksi Bank Indonesia</span>
  <h1 class="hero-title">Analisis Nilai Tukar / Kurs Transaksi BI</h1>
  <p class="hero-subtitle">Eksplorasi pergerakan nilai tukar harian (Buy, Sell, dan Mid) terhadap Rupiah dari data <b>bi.csv</b>, simulasi transaksi, tren MA-30, serta stabilitas kurs untuk <b>Kelompok B</b>.</p>
</div>
""",
        unsafe_allow_html=True,
    )
    if bi_df.empty:
        st.warning(
            "File `bi.csv` belum ditemukan di folder proyek. Pastikan `bi.csv` berada satu folder dengan `app.py` dan sudah di-push ke GitHub."
        )
=======
    <div class="hero-box">
        <span class="hero-badge">Nilai Tukar / Kurs Transaksi Bank Indonesia</span>
        <h1 class="hero-title">Analisis Nilai Tukar / Kurs Transaksi BI</h1>
        <p class="hero-subtitle">Eksplorasi pergerakan nilai tukar harian (Buy, Sell, dan Mid) terhadap Rupiah dari data <b>bi.csv</b>, simulasi transaksi, tren MA-30, serta stabilitas kurs untuk <b>Kelompok B</b>.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )

    if bi_df.empty:
        st.warning("File `bi.csv` belum ditemukan di folder proyek. Pastikan `bi.csv` berada satu folder dengan `app.py`.")
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
        return

    currencies = sorted(bi_df["base"].unique().tolist())
    default_idx = currencies.index("USD") if "USD" in currencies else 0

    col_f1, col_f2 = st.columns([1.2, 1])
    with col_f1:
        curr = st.selectbox("Pilih Mata Uang (Base):", currencies, index=default_idx, key="home_curr")
    sub = bi_df[bi_df["base"] == curr].sort_values("date_dt").reset_index(drop=True)
    dates = sub["date"].tolist()

    with col_f2:
        sel_date = st.selectbox("Pilih Tanggal Acuan:", dates, index=len(dates) - 1, key="home_date")

    idx = sub.index[sub["date"] == sel_date][0]
    latest = sub.loc[idx]
    prev = sub.loc[idx - 1] if idx > 0 else latest
    ref_hist = sub.loc[idx - 252] if idx >= 252 else sub.iloc[0]

    delta_mid = latest["mid"] - prev["mid"]
    delta_pct = (delta_mid / prev["mid"] * 100.0) if prev["mid"] else 0.0
    delta_label = (
        "Stabil"
        if delta_mid == 0
        else (f"▲ {delta_mid:+,.2f} ({delta_pct:+.2f}%)" if delta_mid > 0 else f"▼ {delta_mid:,.2f} ({delta_pct:.2f}%)")
    )
    delta_class = "delta-stable" if delta_mid == 0 else ("delta-up" if delta_mid > 0 else "delta-down")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(
            f"""
<<<<<<< HEAD
<div class="metric-card">
  <div class="card-label">Kurs Tengah ({curr}/IDR)</div>
  <div class="card-value">{latest['mid']:,.2f}</div>
  <span class="card-delta {delta_class}">{delta_label} vs hari sblm</span>
</div>
""",
=======
        <div class="metric-card">
            <div class="card-label">Kurs Tengah ({curr}/IDR)</div>
            <div class="card-value">{latest['mid']:,.2f}</div>
            <span class="card-delta {delta_class}">{delta_label} vs hari sblm</span>
        </div>
        """,
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f"""
<<<<<<< HEAD
<div class="metric-card">
  <div class="card-label">Kurs Beli (Buy)</div>
  <div class="card-value">{latest['buy']:,.2f}</div>
  <span class="card-delta delta-stable">Tanggal: {latest['date']}</span>
</div>
""",
=======
        <div class="metric-card">
            <div class="card-label">Kurs Beli (Buy)</div>
            <div class="card-value">{latest['buy']:,.2f}</div>
            <span class="card-delta delta-stable">Tanggal: {latest['date']}</span>
        </div>
        """,
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            f"""
<<<<<<< HEAD
<div class="metric-card">
  <div class="card-label">Kurs Jual (Sell)</div>
  <div class="card-value">{latest['sell']:,.2f}</div>
  <span class="card-delta delta-up">Selisih Buy-Sell: {latest['spread']:,.2f}</span>
</div>
""",
=======
        <div class="metric-card">
            <div class="card-label">Kurs Jual (Sell)</div>
            <div class="card-value">{latest['sell']:,.2f}</div>
            <span class="card-delta delta-up">Selisih Buy-Sell: {latest['spread']:,.2f}</span>
        </div>
        """,
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
            unsafe_allow_html=True,
        )
    with c4:
        st.markdown(
            f"""
<<<<<<< HEAD
<div class="metric-card">
  <div class="card-label">Spread Jual-Beli (%)</div>
  <div class="card-value">{latest['spread_pct']:.2f}%</div>
  <span class="card-delta delta-down">Periode {sub['date'].min()} – {sub['date'].max()}</span>
</div>
""",
=======
        <div class="metric-card">
            <div class="card-label">Spread Jual-Beli (%)</div>
            <div class="card-value">{latest['spread_pct']:.2f}%</div>
            <span class="card-delta delta-down">Periode {sub['date'].min()} – {sub['date'].max()}</span>
        </div>
        """,
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    min_val = float(sub["mid"].min())
    max_val = float(sub["mid"].max())
    mean_val = float(sub["mid"].mean())
    low_band = min_val + (max_val - min_val) / 3.0
    high_band = min_val + 2.0 * (max_val - min_val) / 3.0

    col_left, col_right = st.columns([1.15, 1])
    with col_left:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader(f"Indikator Kurs Tengah {curr}/IDR (Gauge)")
        fig_gauge = go.Figure(
            go.Indicator(
                mode="gauge+number+delta",
                value=float(latest["mid"]),
<<<<<<< HEAD
                delta={
                    "reference": float(ref_hist["mid"]),
                    "valueformat": ",.2f",
                    "increasing": {"color": "#fb7185"},
                    "decreasing": {"color": "#00f5a0"},
                },
=======
                delta={"reference": float(ref_hist["mid"]), "valueformat": ",.2f"},
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
                number={"valueformat": ",.2f", "font": {"color": "#ffffff", "size": 36}},
                title={"text": f"Posisi vs Rata-rata Historis ({mean_val:,.2f} IDR)", "font": {"color": "#ffffff", "size": 15}},
                gauge={
                    "axis": {"range": [min_val, max_val], "tickcolor": "#ffffff"},
                    "bar": {"color": "#00f5a0", "thickness": 0.35},
                    "bgcolor": "rgba(255,255,255,0.08)",
<<<<<<< HEAD
                    "borderwidth": 1,
                    "bordercolor": "rgba(255,255,255,0.25)",
=======
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
                    "steps": [
                        {"range": [min_val, low_band], "color": "rgba(56, 189, 248, 0.35)"},
                        {"range": [low_band, high_band], "color": "rgba(0, 245, 160, 0.35)"},
                        {"range": [high_band, max_val], "color": "rgba(251, 113, 133, 0.35)"},
                    ],
                    "threshold": {"line": {"color": "#ffffff", "width": 4}, "thickness": 0.75, "value": mean_val},
                },
            )
<<<<<<< HEAD
        )
        fig_gauge.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font={"color": "#ffffff"},
            height=300,
            margin=dict(l=20, r=20, t=40, b=20),
        )
        st.plotly_chart(fig_gauge, width="stretch")
=======
        )
        fig_gauge.update_layout(paper_bgcolor="rgba(0,0,0,0)", font={"color": "#ffffff"}, height=300, margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig_gauge, use_container_width=True)
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_right:
        st.markdown(
            f"""
<<<<<<< HEAD
<div class="glass-panel" style="height: 100%;">
  <h3 style="color:#ffffff;">Nilai Tukar / Kurs Transaksi BI & Stabilitas Rupiah</h3>
  <p style="color:#ffffff; line-height:1.65; font-size:0.93rem;">
    <b>Nilai Tukar / Kurs Transaksi Bank Indonesia</b> mencerminkan kurs jual dan beli valas terhadap IDR pada data <b>bi.csv</b> sebagai acuan pemantauan nilai tukar dan kondisi likuiditas pasar.
  </p>
  <ul style="color:#ffffff; line-height:1.75; font-size:0.9rem; padding-left:1.1rem;">
    <li><b>Kurs Buy & Sell:</b> Kurs beli mencerminkan sisi permintaan valas/penawaran IDR dan kurs jual mencerminkan sebaliknya.</li>
    <li><b>Lebar Spread:</b> Selisih (<i>Sell - Buy</i>) mengindikasikan rentang transaksi; spread yang melebar sering menyertai gejolak pasar.</li>
    <li><b>Inflasi & Transmisi Ekonomi:</b> Pelemahan kurs berpotensi meningkatkan biaya barang impor (<i>imported inflation</i>) dan memengaruhi ekspektasi pasar.</li>
  </ul>
  <p style="color:#ffffff; font-size:0.84rem; margin-top:0.8rem; margin-bottom:0;">
    <i>Data aktual <code>bi.csv</code> ({sub['date'].min()} s.d. {sub['date'].max()}) untuk Kelompok B — ELA6105.</i>
  </p>
</div>
""",
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    med_val = float(sub["mid"].median())
    std_val = float(sub["mid"].std())
    valid_ret = sub.dropna(subset=["daily_return_pct"])
    max_jump = valid_ret.loc[valid_ret["daily_return_pct"].idxmax()] if not valid_ret.empty else None
    max_drop = valid_ret.loc[valid_ret["daily_return_pct"].idxmin()] if not valid_ret.empty else None
    jump_txt = f"{max_jump['daily_return_pct']:+.2f}% ({max_jump['date']})" if max_jump is not None else "-"
    drop_txt = f"{max_drop['daily_return_pct']:+.2f}% ({max_drop['date']})" if max_drop is not None else "-"

    col_calc, col_stat = st.columns([1.1, 1])
    with col_calc:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader(f"Simulasi Konversi Nilai Tukar ({latest['date']})")
        arah = st.radio(
            "Arah Transaksi:",
            [
                f"{curr} → IDR (Kurs Buy: {latest['buy']:,.2f})",
                f"IDR → {curr} (Kurs Sell: {latest['sell']:,.2f})",
            ],
            key="home_sim_dir",
        )
        if arah.startswith(f"{curr} → IDR"):
            nom_valas = st.number_input(f"Jumlah {curr}:", min_value=0.0, value=100.0, step=50.0, key="home_nom_valas")
            estimasi_idr = nom_valas * latest["buy"]
            st.markdown(
                f"""
<div style="margin-top:0.7rem; padding:0.9rem 1.1rem; border-radius:14px; background:rgba(0,245,160,0.16); border:1px solid rgba(0,245,160,0.5);">
  <div style="font-size:0.85rem; color:#ffffff;">Estimasi Penerimaan Rupiah:</div>
  <div style="font-size:1.55rem; font-weight:800; color:#ffffff;">Rp {estimasi_idr:,.2f}</div>
</div>
""",
                unsafe_allow_html=True,
            )
        else:
            nom_idr = st.number_input("Jumlah Rupiah (IDR):", min_value=0.0, value=10_000_000.0, step=500_000.0, key="home_nom_idr")
            perolehan = (nom_idr / latest["sell"]) if latest["sell"] > 0 else 0.0
            st.markdown(
                f"""
<div style="margin-top:0.7rem; padding:0.9rem 1.1rem; border-radius:14px; background:rgba(0,217,245,0.16); border:1px solid rgba(0,217,245,0.5);">
  <div style="font-size:0.85rem; color:#ffffff;">Estimasi Perolehan Valas:</div>
  <div style="font-size:1.55rem; font-weight:800; color:#ffffff;">{perolehan:,.4f} {curr}</div>
</div>
""",
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)

    with col_stat:
        st.markdown(
            f"""
<div class="glass-panel" style="height: 100%;">
  <h3 style="color:#ffffff;">Ringkasan Statistik {curr}/IDR</h3>
  <p style="color:#ffffff; font-size:0.84rem; margin-top:-6px;">
    {len(sub):,} observasi harian ({sub['date'].min()} s.d. {sub['date'].max()})
  </p>
  <ul style="color:#ffffff; line-height:1.75; font-size:0.9rem; padding-left:1.1rem; margin-bottom:0;">
    <li><b>Rata-rata & Median Mid:</b> {mean_val:,.2f} IDR (Median: {med_val:,.2f} IDR)</li>
    <li><b>Rentang Min – Maks:</b> {min_val:,.2f} – {max_val:,.2f} IDR</li>
    <li><b>Volatilitas (Std. Deviasi Mid):</b> {std_val:,.2f} IDR</li>
    <li><b>Lonjakan Harian Tertinggi:</b> <span style="color:#ffffff;">{jump_txt}</span></li>
    <li><b>Penurunan Harian Terdalam:</b> <span style="color:#ffffff;">{drop_txt}</span></li>
  </ul>
</div>
""",
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)
=======
        <div class="glass-panel" style="height: 100%;">
            <h3 style="color:#ffffff;">Nilai Tukar / Kurs Transaksi BI &amp; Stabilitas Rupiah</h3>
            <p style="color:#ffffff; line-height:1.65; font-size:0.93rem;">
                <b>Nilai Tukar / Kurs Transaksi Bank Indonesia</b> mencerminkan kurs jual dan beli valas terhadap IDR pada data <b>bi.csv</b> sebagai acuan pemantauan nilai tukar dan kondisi likuiditas pasar.
            </p>
            <ul style="color:#ffffff; line-height:1.75; font-size:0.9rem; padding-left:1.1rem;">
                <li><b>Kurs Buy &amp; Sell:</b> Kurs beli mencerminkan sisi permintaan valas/penawaran IDR dan kurs jual mencerminkan sebaliknya.</li>
                <li><b>Lebar Spread:</b> Selisih (<i>Sell - Buy</i>) mengindikasikan rentang transaksi; spread yang melebar sering menyertai gejolak pasar.</li>
                <li><b>Inflasi &amp; Transmisi Ekonomi:</b> Pelemahan kurs berpotensi meningkatkan biaya barang impor (<i>imported inflation</i>).</li>
            </ul>
        </div>
        """,
            unsafe_allow_html=True,
        )
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)

    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.subheader(f"Tren Kurs Tengah & Moving Average 30 Hari ({curr}/IDR)")
    trend_df = sub.copy()
    trend_df["ma30"] = trend_df["mid"].rolling(30, min_periods=5).mean()
    fig_trend = go.Figure()
<<<<<<< HEAD
    fig_trend.add_trace(
        go.Scatter(
            x=trend_df["date_dt"],
            y=trend_df["mid"],
            mode="lines",
            name="Kurs Tengah (Mid)",
            line=dict(color="#00d9f5", width=2),
        )
    )
    fig_trend.add_trace(
        go.Scatter(
            x=trend_df["date_dt"],
            y=trend_df["ma30"],
            mode="lines",
            name="MA-30 Hari",
            line=dict(color="#00f5a0", width=2.4, dash="dot"),
        )
    )
=======
    fig_trend.add_trace(go.Scatter(x=trend_df["date_dt"], y=trend_df["mid"], mode="lines", name="Kurs Tengah (Mid)", line=dict(color="#00d9f5", width=2)))
    fig_trend.add_trace(go.Scatter(x=trend_df["date_dt"], y=trend_df["ma30"], mode="lines", name="MA-30 Hari", line=dict(color="#00f5a0", width=2.4, dash="dot")))
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
    fig_trend.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.03)",
        font={"color": "#ffffff"},
        xaxis=dict(title="Tanggal", gridcolor="rgba(255,255,255,0.1)"),
        yaxis=dict(title="IDR", gridcolor="rgba(255,255,255,0.1)"),
        hovermode="x unified",
        height=310,
<<<<<<< HEAD
        margin=dict(l=15, r=15, t=20, b=15),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    st.plotly_chart(fig_trend, width="stretch")
=======
    )
    st.plotly_chart(fig_trend, use_container_width=True)
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
    st.markdown("</div>", unsafe_allow_html=True)


# ==========================================
# 5. HALAMAN 2: DATA & FILTER INTERAKTIF
# ==========================================
def page_data():
    st.markdown(
        """
<<<<<<< HEAD
<div class="hero-box" style="padding: 1.5rem 2rem;">
  <h2 class="hero-title" style="font-size:2rem;">Eksplorasi Data Nilai Tukar / Kurs Transaksi</h2>
  <p class="hero-subtitle">Filter, tinjau, dan unduh dataset nilai tukar harian (Buy, Sell, Mid, dan Spread) dari <b>bi.csv</b>.</p>
</div>
""",
        unsafe_allow_html=True,
    )
=======
    <div class="hero-box" style="padding: 1.5rem 2rem;">
        <h2 class="hero-title" style="font-size:2rem;">Eksplorasi Data Nilai Tukar / Kurs Transaksi</h2>
        <p class="hero-subtitle">Filter, tinjau, dan unduh dataset nilai tukar harian (Buy, Sell, Mid, dan Spread) dari <b>bi.csv</b>.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )

>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
    if bi_df.empty:
        st.warning("File `bi.csv` belum ditemukan.")
        return

    all_curr = sorted(bi_df["base"].unique().tolist())
    all_years = sorted(bi_df["tahun"].unique().tolist())

    c_f1, c_f2 = st.columns([1, 1.5])
    with c_f1:
        curr_sel = st.selectbox(
            "Pilih Mata Uang (Base):",
            all_curr,
            index=all_curr.index("USD") if "USD" in all_curr else 0,
            key="data_curr",
        )
    with c_f2:
<<<<<<< HEAD
        tahun_pilihan = st.multiselect(
            "Filter Berdasarkan Tahun:",
            options=all_years,
            default=all_years[-3:] if len(all_years) >= 3 else all_years,
            key="data_years",
        )
=======
        tahun_pilihan = st.multiselect("Filter Berdasarkan Tahun:", options=all_years, default=all_years[-3:] if len(all_years) >= 3 else all_years, key="data_years")
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)

    df_filtered = bi_df[(bi_df["base"] == curr_sel) & (bi_df["tahun"].isin(tahun_pilihan))].sort_values("date_dt", ascending=False).copy()

    max_mid_txt = f"{df_filtered['mid'].max():,.2f}" if not df_filtered.empty else "-"
    min_mid_txt = f"{df_filtered['mid'].min():,.2f}" if not df_filtered.empty else "-"

<<<<<<< HEAD
    c_m1, c_m2, c_m3 = st.columns(3)
    with c_m1:
        st.markdown(
            f"""
<div class="metric-card">
  <div class="card-label">Jumlah Observasi</div>
  <div class="card-value">{len(df_filtered):,} Hari</div>
</div>
""",
            unsafe_allow_html=True,
        )
    with c_m2:
        st.markdown(
            f"""
<div class="metric-card">
  <div class="card-label">Kurs Tengah Tertinggi ({curr_sel})</div>
  <div class="card-value">{max_mid_txt}</div>
</div>
""",
            unsafe_allow_html=True,
        )
    with c_m3:
        st.markdown(
            f"""
<div class="metric-card">
  <div class="card-label">Kurs Tengah Terendah ({curr_sel})</div>
  <div class="card-value">{min_mid_txt}</div>
</div>
""",
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    show_cols = ["date", "base", "quote", "buy", "sell", "mid", "spread", "spread_pct", "daily_return_pct"]
    st.dataframe(df_filtered[show_cols], width="stretch", height=400)
    st.markdown("</div>", unsafe_allow_html=True)
=======
    show_cols = ["date", "base", "quote", "buy", "sell", "mid", "spread", "spread_pct", "daily_return_pct"]
    st.dataframe(df_filtered[show_cols], use_container_width=True, height=400)
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)

    csv_bytes = df_filtered[show_cols].to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Unduh Data (CSV)",
        data=csv_bytes,
        file_name=f"kurs_transaksi_{curr_sel.lower()}_kelompok_b.csv",
        mime="text/csv",
    )


# ==========================================
# 6. HALAMAN 3: VISUALISASI INTERAKTIF
# ==========================================
def page_visualisasi():
    st.markdown(
        """
<<<<<<< HEAD
<div class="hero-box" style="padding: 1.5rem 2rem;">
  <h2 class="hero-title" style="font-size:2rem;">Visualisasi Nilai Tukar / Kurs Transaksi</h2>
  <p class="hero-subtitle">Analisis pergerakan Buy, Sell, Mid, dan Spread berdasarkan data aktual <b>bi.csv</b> untuk <b>Kelompok B</b>.</p>
</div>
""",
        unsafe_allow_html=True,
    )
=======
    <style>
        .vis-kpi-grid {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 0.85rem;
            margin: 0.75rem 0 1.15rem 0;
        }
        .vis-kpi-card {
            background: rgba(255, 255, 255, 0.06);
            border: 1px solid rgba(255, 255, 255, 0.16);
            border-radius: 14px;
            padding: 0.9rem 1.05rem;
        }
        .vis-kpi-label {
            font-size: 0.72rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #a5f3fc;
            margin-bottom: 0.3rem;
        }
        .vis-kpi-val {
            font-size: 1.35rem;
            font-weight: 800;
            color: #00f5a0;
        }
        .vis-materi {
            background: rgba(0, 245, 160, 0.08);
            border-left: 4px solid #00f5a0;
            border-radius: 10px;
            padding: 0.95rem 1.2rem;
            margin-top: 0.9rem;
            color: #ffffff;
            line-height: 1.6;
            font-size: 0.93rem;
        }
        .vis-materi ul {
            margin: 0.45rem 0 0 0;
            padding-left: 1.2rem;
        }
        .vis-materi li {
            margin-bottom: 0.3rem;
        }
    </style>
    <div class="hero-box" style="padding: 1.5rem 2rem;">
        <h2 class="hero-title" style="font-size:2rem;">Visualisasi Nilai Tukar / Kurs Transaksi</h2>
        <p class="hero-subtitle">Analisis pergerakan Buy, Sell, Mid, dan Spread berdasarkan data aktual <b>bi.csv</b> untuk <b>Kelompok B</b>.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )

>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
    if bi_df.empty:
        st.warning("File `bi.csv` belum ditemukan.")
        return

<<<<<<< HEAD
    currencies = sorted(bi_df["base"].unique().tolist())
    curr = st.selectbox(
        "Pilih Mata Uang (Base):",
        currencies,
        index=currencies.index("USD") if "USD" in currencies else 0,
        key="vis_curr",
    )
    sub = bi_df[bi_df["base"] == curr].sort_values("date_dt").copy()
=======
    df_vis = bi_df.copy()
    df_vis["date_dt"] = pd.to_datetime(df_vis["date_dt"], errors="coerce")
    df_vis = df_vis.dropna(subset=["date_dt"]).sort_values("date_dt")
    if "tahun" not in df_vis.columns:
        df_vis["tahun"] = df_vis["date_dt"].dt.year
    if "spread" not in df_vis.columns:
        df_vis["spread"] = df_vis["sell"] - df_vis["buy"]
    if "spread_pct" not in df_vis.columns:
        df_vis["spread_pct"] = np.where(df_vis["mid"] > 0, (df_vis["spread"] / df_vis["mid"]) * 100.0, 0.0)

    currencies = sorted(df_vis["base"].dropna().unique().tolist())
    c_curr, c_yr, c_ma = st.columns([1.2, 1.8, 1])
    with c_curr:
        curr = st.selectbox(
            "Pilih Mata Uang (Base):",
            currencies,
            index=currencies.index("USD") if "USD" in currencies else 0,
            key="vis_curr",
        )

    sub_all = df_vis[df_vis["base"] == curr].sort_values("date_dt").copy()
    years = sorted(sub_all["tahun"].dropna().unique().tolist())
    with c_yr:
        selected_years = st.multiselect("Filter Tahun:", years, default=[], key="vis_years")
    with c_ma:
        ma_window = st.selectbox("MA (Hari):", [7, 14, 30, 60], index=2, key="vis_ma")

    sub = sub_all[sub_all["tahun"].isin(selected_years)].copy() if selected_years else sub_all.copy()
    if sub.empty:
        st.info("Tidak ada data untuk filter tahun yang dipilih.")
        return

    sub["ma_mid"] = sub["mid"].rolling(ma_window, min_periods=1).mean()
    sub["daily_ret_pct"] = sub["mid"].pct_change() * 100.0

    latest = sub.iloc[-1]
    mean_mid = float(sub["mid"].mean())
    mean_spread = float(sub["spread"].mean())
    vol_pct = float(sub["daily_ret_pct"].std()) if sub["daily_ret_pct"].notna().any() else 0.0

    st.markdown(
        f"""
    <div class="vis-kpi-grid">
        <div class="vis-kpi-card">
            <div class="vis-kpi-label">Kurs Tengah Terakhir ({curr}/IDR)</div>
            <div class="vis-kpi-val">{latest["mid"]:,.2f}</div>
        </div>
        <div class="vis-kpi-card">
            <div class="vis-kpi-label">Rata-rata Periode</div>
            <div class="vis-kpi-val">{mean_mid:,.2f}</div>
        </div>
        <div class="vis-kpi-card">
            <div class="vis-kpi-label">Spread Rata-rata</div>
            <div class="vis-kpi-val">{mean_spread:,.2f}</div>
        </div>
        <div class="vis-kpi-card">
            <div class="vis-kpi-label">Volatilitas Harian</div>
            <div class="vis-kpi-val">{vol_pct:.2f}%</div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)

    tab1, tab2, tab3 = st.tabs(["Kurs Buy, Sell & Mid", "Pergerakan Spread", "Perbandingan Antar Mata Uang"])

    with tab1:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader(f"Pergerakan Kurs Buy, Sell, dan Mid ({curr}/IDR)")
        fig_bms = go.Figure()
        fig_bms.add_trace(go.Scatter(x=sub["date_dt"], y=sub["sell"], mode="lines", name="Sell", line=dict(color="#fda4af", width=1.8)))
        fig_bms.add_trace(go.Scatter(x=sub["date_dt"], y=sub["mid"], mode="lines", name="Mid", line=dict(color="#00f5a0", width=2.2)))
        fig_bms.add_trace(go.Scatter(x=sub["date_dt"], y=sub["buy"], mode="lines", name="Buy", line=dict(color="#7dd3fc", width=1.8)))
        fig_bms.add_trace(go.Scatter(x=sub["date_dt"], y=sub["ma_mid"], mode="lines", name=f"MA-{ma_window}", line=dict(color="#e2e8f0", width=1.6, dash="dot")))
        fig_bms.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(255,255,255,0.03)",
            font=dict(color="#ffffff"),
            xaxis=dict(title="Tanggal", gridcolor="rgba(255,255,255,0.1)"),
            yaxis=dict(title="IDR", gridcolor="rgba(255,255,255,0.1)"),
            hovermode="x unified",
            height=450,
        )
<<<<<<< HEAD
        st.plotly_chart(fig_bms, width="stretch")
=======
        st.plotly_chart(fig_bms, use_container_width=True)

        selisih_pct = ((latest["mid"] - mean_mid) / mean_mid) * 100.0 if mean_mid else 0.0
        st.markdown(
            f"""
        <div class="vis-materi">
            <b>Materi &amp; Analisis Tren ({curr}/IDR):</b> Pada <b>{latest["date_dt"].strftime("%Y-%m-%d")}</b>,
            kurs tengah berada di <b>{latest["mid"]:,.2f} IDR</b> (<b>{selisih_pct:+.2f}%</b> dari rata-rata periode <b>{mean_mid:,.2f} IDR</b>).
            <ul>
                <li><b>Mid (Kurs Tengah):</b> Acuan valuasi dari rata-rata <code>Buy</code> dan <code>Sell</code>; pada USD/IDR rata-rata historis 2016–2026 berada di kisaran 14,881.06 IDR.</li>
                <li><b>MA-{ma_window} Hari:</b> Menghaluskan fluktuasi harian agar arah tren menengah lebih mudah dibaca.</li>
                <li><b>Implikasi Makro:</b> Kurs yang bertahan di atas rata-rata berpotensi memicu <i>imported inflation</i> dan memengaruhi ekspektasi suku bunga.</li>
            </ul>
        </div>
        """,
            unsafe_allow_html=True,
        )
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
        st.markdown("</div>", unsafe_allow_html=True)

    with tab2:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader(f"Spread Jual-Beli (Sell - Buy) ({curr}/IDR)")
        fig_sp = go.Figure()
        fig_sp.add_trace(
            go.Scatter(
                x=sub["date_dt"],
                y=sub["spread"],
                mode="lines",
                name="Spread (IDR)",
                line=dict(color="#00d9f5", width=2),
                fill="tozeroy",
                fillcolor="rgba(0, 217, 245, 0.14)",
            )
        )
        fig_sp.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(255,255,255,0.03)",
            font=dict(color="#ffffff"),
            xaxis=dict(title="Tanggal", gridcolor="rgba(255,255,255,0.1)"),
            yaxis=dict(title="Selisih IDR", gridcolor="rgba(255,255,255,0.1)"),
            hovermode="x unified",
            height=430,
        )
<<<<<<< HEAD
        st.plotly_chart(fig_sp, width="stretch")
=======
        st.plotly_chart(fig_sp, use_container_width=True)

        avg_sp_pct = float(sub["spread_pct"].mean()) if sub["spread_pct"].notna().any() else 0.0
        peak_row = sub.loc[sub["spread"].idxmax()]
        st.markdown(
            f"""
        <div class="vis-materi">
            <b>Materi Likuiditas &amp; Spread:</b> Rata-rata spread periode ini <b>{mean_spread:,.2f} IDR</b>
            (<b>{avg_sp_pct:.2f}%</b> dari <i>mid</i>), dengan puncak <b>{peak_row["spread"]:,.2f} IDR</b> pada <b>{peak_row["date_dt"].strftime("%Y-%m-%d")}</b>.
            <ul>
                <li><b>Stabilitas Kuotasi:</b> Pada USD/IDR (2026-12-09), spread 183.80 IDR (~1.00%) mencerminkan rentang transaksi yang relatif konsisten.</li>
                <li><b>Biaya Konversi:</b> Semakin lebar spread, semakin besar selisih biaya tukar pada simulasi transaksi di halaman <b>Home</b>.</li>
            </ul>
        </div>
        """,
            unsafe_allow_html=True,
        )
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
        st.markdown("</div>", unsafe_allow_html=True)

    with tab3:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader("Perbandingan Kurs Tengah Terbaru Antar Mata Uang")
        df_comp = df_vis[df_vis["tahun"].isin(selected_years)].copy() if selected_years else df_vis.copy()
        latest_all = df_comp.sort_values("date_dt").groupby("base", as_index=False).last()
        peer_codes = ["USD", "SGD", "EUR", "GBP", "JPY", "AUD", "CNY", "MYR"]
        top_peers = latest_all[latest_all["base"].isin(peer_codes)].sort_values("mid", ascending=False)
        if top_peers.empty:
            top_peers = latest_all.sort_values("mid", ascending=False).head(8)

        fig_bar = px.bar(
            top_peers,
            x="base",
            y="mid",
            color="base",
            text_auto=",.2f",
            labels={"base": "Mata Uang", "mid": "Kurs Tengah Terakhir (IDR)"},
        )
        fig_bar.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(255,255,255,0.03)",
            font=dict(color="#ffffff"),
            showlegend=False,
            height=430,
        )
<<<<<<< HEAD
        st.plotly_chart(fig_bar, width="stretch")
        st.markdown("</div>", unsafe_allow_html=True)
=======
        st.plotly_chart(fig_bar, use_container_width=True)
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)

        tabel = top_peers[["base", "date_dt", "buy", "sell", "mid", "spread", "spread_pct"]].copy()
        tabel["date_dt"] = tabel["date_dt"].dt.strftime("%Y-%m-%d")
        tabel["spread_pct"] = tabel["spread_pct"].round(2)
        tabel.columns = ["Mata Uang", "Tanggal", "Buy", "Sell", "Mid", "Spread (IDR)", "Spread (%)"]
        st.dataframe(tabel, use_container_width=True, hide_index=True)

        st.markdown(
            """
        <div class="vis-materi">
            <b>Materi Perbandingan Valas:</b> Nominal IDR yang lebih besar pada satu mata uang tidak otomatis berarti volatilitasnya lebih tinggi.
            Bandingkan juga kolom <b>Spread (%)</b> serta pergerakan <i>daily_return_pct</i> di tab <b>Data</b> untuk menilai risiko transaksi lintas mata uang.
        </div>
        """,
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# 7. HALAMAN 4: PROFIL KELOMPOK B
# ==========================================
<<<<<<< HEAD
PROFIL_CSS = """
<style>
.pf-ticker{overflow:hidden;white-space:nowrap;border-radius:50px;margin:-0.6rem 0 1.6rem;padding:8px 0;
  background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.15);backdrop-filter:blur(10px)}
.pf-ticker div{display:inline-block;padding-left:100%;animation:pfTick 28s linear infinite;
  font-weight:600;font-size:.85rem;letter-spacing:.5px;color:#a5f3fc}
.pf-ticker b{color:#6ee7b7;margin:0 .35rem 0 1.6rem}
@keyframes pfTick{to{transform:translateX(-100%)}}

.pf-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:1.5rem;perspective:1300px}
.pf-card{position:relative;overflow:hidden;text-align:center;padding:2rem 1.2rem 1.3rem;border-radius:28px;
  background:linear-gradient(160deg,rgba(255,255,255,.15),rgba(255,255,255,.04));
  border:1px solid rgba(255,255,255,.22);backdrop-filter:blur(14px);
  box-shadow:0 18px 38px rgba(0,0,0,.38),inset 0 1px 0 rgba(255,255,255,.35);
  transform-style:preserve-3d;animation:pfIn .8s cubic-bezier(.2,.8,.2,1) both;animation-delay:var(--d);
  transition:transform .5s cubic-bezier(.2,.8,.2,1),box-shadow .5s}
.pf-card:hover{transform:translateY(-12px) rotateX(6deg) rotateY(-7deg);
  box-shadow:0 34px 60px rgba(0,0,0,.5),0 0 44px rgba(0,245,160,.28)}
.pf-card::after{content:"";position:absolute;inset:0;pointer-events:none;
  background:linear-gradient(115deg,transparent 30%,rgba(255,255,255,.3) 48%,transparent 66%);
  transform:translateX(-130%);transition:transform .9s}
.pf-card:hover::after{transform:translateX(130%)}
.pf-card.ketua{border-color:rgba(0,245,160,.6);box-shadow:0 18px 38px rgba(0,0,0,.38),0 0 34px rgba(0,245,160,.3)}
@keyframes pfIn{from{opacity:0;transform:translateY(40px) rotateX(-12deg)}to{opacity:1}}

.pf-num{position:absolute;top:-6px;right:14px;font-size:5.2rem;font-weight:800;color:rgba(255,255,255,.07);line-height:1}
.pf-coin{position:absolute;font-weight:800;color:#6ee7b7;opacity:.22;animation:pfFloat 6s ease-in-out infinite}
.pf-coin.c1{top:16px;left:16px;font-size:1.3rem}
.pf-coin.c2{top:90px;right:14px;font-size:1.6rem;animation-delay:-2s;color:#a5f3fc}
.pf-coin.c3{top:150px;left:12px;font-size:1.1rem;animation-delay:-4s}
@keyframes pfFloat{0%,100%{transform:translateY(0) rotate(-8deg)}50%{transform:translateY(-14px) rotate(8deg)}}

.pf-ring{position:relative;width:132px;height:132px;margin:0 auto 1.1rem;transform:translateZ(40px)}
.pf-ring::before{content:"";position:absolute;inset:-6px;border-radius:50%;
  background:conic-gradient(#00f5a0,#00d9f5,#6366f1,#00f5a0);animation:pfSpin 5s linear infinite;
  box-shadow:0 0 30px rgba(0,245,160,.5)}
@keyframes pfSpin{to{transform:rotate(360deg)}}
.pf-photo{position:relative;z-index:1;width:100%;height:100%;border-radius:50%;overflow:hidden;
  border:5px solid #0b132b;background:linear-gradient(135deg,#114b5f,#028090);
  display:flex;align-items:center;justify-content:center;font-size:2.6rem;font-weight:800;color:#fff}
.pf-photo img{width:100%;height:100%;object-fit:cover;object-position:center 20%;display:block}
.pf-crown{position:absolute;z-index:2;top:-22px;left:50%;transform:translateX(-50%) rotate(-8deg);font-size:1.8rem;
  filter:drop-shadow(0 4px 8px rgba(0,0,0,.5));animation:pfFloat 4s ease-in-out infinite}

.pf-role{display:inline-block;padding:5px 14px;border-radius:50px;font-size:.7rem;font-weight:800;
  letter-spacing:1.3px;text-transform:uppercase;color:#06283d;background:linear-gradient(90deg,#00f5a0,#00d9f5);
  box-shadow:0 4px 14px rgba(0,245,160,.4)}
.pf-name{margin:.7rem 0 .2rem;font-size:1.3rem;font-weight:800;color:#fff}
.pf-nim{display:inline-block;margin:.2rem 0 .6rem;padding:3px 12px;border-radius:8px;font-size:.8rem;font-weight:700;
  color:#a5f3fc;background:rgba(0,0,0,.28);border:1px dashed rgba(165,243,252,.45);letter-spacing:.8px}
.pf-job{font-size:.88rem;color:#e6fffa;margin:0 0 .8rem}
.pf-tags span{display:inline-block;margin:2px;padding:3px 10px;border-radius:50px;font-size:.7rem;font-weight:600;
  background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.2)}
.pf-spark{width:100%;height:42px;margin-top:.7rem;opacity:.9}
.pf-spark polyline{fill:none;stroke:url(#pfg);stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round;
  stroke-dasharray:300;stroke-dashoffset:300;animation:pfDraw 2.4s .6s ease forwards}
@keyframes pfDraw{to{stroke-dashoffset:0}}
</style>
"""

# ---- EDIT DI SINI: nama, NIM, peran, tag, dan kata kunci nama file foto tiap anggota ----
# "foto_keys" = potongan nama yang dicari di nama file foto (huruf besar/kecil tidak berpengaruh).
# Contoh: file "syawal.jpg" atau "Nayla Syawal.png" otomatis masuk ke kartu Nayla Syawal Leva Mbolik.
MEMBERS = [
    {"role": "Anggota 1", "name": "Cheryll Zahra Sofiarossa", "nim": "021002401012",
     "job": "Koordinator & Analisis Data", "tags": ["Koordinasi", "Analisis", "Data"],
     "foto_keys": ["cheryll", "cheryl", "zahra", "sofiarossa"]},
    {"role": "Anggota 2", "name": "Putri Shalwa Ramadhanti", "nim": "021002401006",
     "job": "Pengolahan Dataset & Python", "tags": ["Python", "Dataset", "Pandas"],
     "foto_keys": ["shalwa", "salwa", "ramadhanti", "putri"]},
    {"role": "Anggota 3", "name": "Nayla Syawal Leva Mbolik", "nim": "021002401005",
     "job": "Visualisasi & Desain UI", "tags": ["Plotly", "UI", "Desain"],
     "foto_keys": ["syawal", "nayla", "leva", "mbolik"]},
    {"role": "Anggota 4", "name": "Arum Salsabila Putri", "nim": "021002405004",
     "job": "Dokumentasi & Laporan", "tags": ["Dokumentasi", "Laporan", "Riset"],
     "foto_keys": ["arum", "salsabila"]},
]

# Folder foto yang dicari (urut prioritas). Folder Anda bernama "foto profile".
FOTO_DIRS = ["foto profile", "foto_profile", "foto-profile", "fotoprofile", "foto"]
FOTO_EXTS = (".jpg", ".jpeg", ".png", ".webp")

SPARKS = [
    "0,32 20,26 40,30 60,14 80,20 100,6 120,12",
    "0,20 20,28 40,16 60,24 80,10 100,18 120,8",
    "0,30 20,18 40,24 60,10 80,16 100,8 120,4",
    "0,26 20,30 40,18 60,22 80,12 100,14 120,6",
]


def _base_dir():
    return os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()


def _list_foto_files():
    """Kumpulkan semua file gambar di folder foto profile."""
    files = []
    for d in FOTO_DIRS:
        folder = os.path.join(_base_dir(), d)
        if os.path.isdir(folder):
            for fn in sorted(os.listdir(folder)):
                if fn.lower().endswith(FOTO_EXTS):
                    files.append(os.path.join(folder, fn))
    return files


def _match_foto_paths():
    """
    Cocokkan setiap file foto ke anggota berdasarkan nama file.
    Kata kunci yang lebih spesifik dicek lebih dulu, sehingga 'putri' tidak
    salah tertukar antara Putri Shalwa dan Arum Salsabila Putri.
    """
    files = _list_foto_files()
    result = {}
    used = set()

    # Tahap 1: cari kata kunci per urutan prioritas (kata kunci ke-1, ke-2, dst.)
    max_keys = max(len(m["foto_keys"]) for m in MEMBERS)
    for level in range(max_keys):
        for i, m in enumerate(MEMBERS, start=1):
            if i in result or level >= len(m["foto_keys"]):
                continue
            key = m["foto_keys"][level].lower()
            for p in files:
                if p in used:
                    continue
                stem = os.path.splitext(os.path.basename(p))[0].lower()
                if key in stem:
                    # 'putri' muncul juga di nama Arum: lewati file yang jelas milik Arum
                    if key == "putri" and any(k in stem for k in ("arum", "salsabila")):
                        continue
                    result[i] = p
                    used.add(p)
                    break

    # Tahap 2 (cadangan): nama file anggota1.jpg ... anggota4.jpg
    for i in range(1, len(MEMBERS) + 1):
        if i in result:
            continue
        for p in files:
            stem = os.path.splitext(os.path.basename(p))[0].lower().replace(" ", "")
            if p not in used and stem == f"anggota{i}":
                result[i] = p
                used.add(p)
                break
    return result


@st.cache_data(show_spinner=False)
def _foto_uri_from_path(path, mtime):
    """Ubah foto jadi data URI (diperkecil agar halaman tetap ringan)."""
    try:
        from PIL import Image, ImageOps

        with Image.open(path) as img:
            img = ImageOps.exif_transpose(img)  # perbaiki foto HP yang miring
            img = img.convert("RGB")
            img.thumbnail((420, 420))
            buf = io.BytesIO()
            img.save(buf, format="JPEG", quality=88)
        return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    except Exception:
        mime = mimetypes.guess_type(path)[0] or "image/jpeg"
        with open(path, "rb") as f:
            return f"data:{mime};base64," + base64.b64encode(f.read()).decode()


def _foto_uri(idx, foto_map):
    path = foto_map.get(idx)
    if not path:
        return None
    return _foto_uri_from_path(path, os.path.getmtime(path))


def page_profil():
    st.markdown(PROFIL_CSS, unsafe_allow_html=True)
=======
MEMBERS = [
    {"role": "Ketua Kelompok", "name": "Cheryll Zahra Sofiarossa", "nim": "021002401012", "job": "Koordinator & Analisis Data", "tags": ["Koordinasi", "Analisis", "Data"]},
    {"role": "Anggota", "name": "Putri Shalwa Ramadhanti", "nim": "021002401006", "job": "Pengolahan Dataset & Python", "tags": ["Python", "Dataset", "Pandas"]},
    {"role": "Anggota", "name": "Nayla Syawal Leva Mbolik", "nim": "021002401005", "job": "Visualisasi & Desain UI", "tags": ["Plotly", "UI", "Desain"]},
    {"role": "Anggota", "name": "Arum Salsabila Putri", "nim": "021002405004", "job": "Dokumentasi & Laporan", "tags": ["Dokumentasi", "Laporan", "Riset"]},
]


def page_profil():
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)
    st.markdown(
        """
<div class="hero-box" style="padding:1.5rem 2rem;">
<h2 class="hero-title" style="font-size:2rem;">Profil Kelompok B</h2>
<p class="hero-subtitle">Mata Kuliah ELA6105 — Analisis Nilai Tukar / Kurs Transaksi Bank Indonesia</p>
</div>
<<<<<<< HEAD
<div class="pf-ticker"><div>
<b>USD/IDR</b>◆<b>EUR/IDR</b>◆<b>JPY/IDR</b>◆<b>SGD/IDR</b>◆<b>GBP/IDR</b>◆<b>AUD/IDR</b>◆<b>CNY/IDR</b>◆<b>MYR/IDR</b>
</div></div>
""",
        unsafe_allow_html=True,
    )

    foto_map = _match_foto_paths()

    cards = []
    for i, m in enumerate(MEMBERS, start=1):
        uri = _foto_uri(i, foto_map)
        initials = "".join(w[0] for w in m["name"].split()[:2]).upper()
        photo = f'<img src="{uri}" alt="{m["name"]}">' if uri else initials
        ketua = i == 1
        crown = '<div class="pf-crown">👑</div>' if ketua else ""
        tags = "".join(f"<span>{t}</span>" for t in m["tags"])
        cards.append(
            f'<div class="pf-card{" ketua" if ketua else ""}" style="--d:{i * 0.12:.2f}s">'
            f'<div class="pf-num">0{i}</div>'
            '<span class="pf-coin c1">Rp</span><span class="pf-coin c2">$</span><span class="pf-coin c3">€</span>'
            f'<div class="pf-ring">{crown}<div class="pf-photo">{photo}</div></div>'
            f'<div class="pf-role">{m["role"]}</div>'
            f'<h3 class="pf-name">{m["name"]}</h3>'
            f'<div class="pf-nim">NIM {m["nim"]}</div>'
            f'<p class="pf-job">{m["job"]}</p>'
            f'<div class="pf-tags">{tags}</div>'
            '<svg class="pf-spark" viewBox="0 0 120 40" preserveAspectRatio="none">'
            '<defs><linearGradient id="pfg"><stop offset="0" stop-color="#00f5a0"/>'
            '<stop offset="1" stop-color="#00d9f5"/></linearGradient></defs>'
            f'<polyline points="{SPARKS[i - 1]}"/></svg>'
            "</div>"
        )
    st.markdown(f'<div class="pf-grid">{"".join(cards)}</div>', unsafe_allow_html=True)

    # Info kecil jika ada foto yang belum ketemu
    missing = [m["name"] for i, m in enumerate(MEMBERS, start=1) if i not in foto_map]
    if missing:
        st.caption(
            "Foto belum ditemukan untuk: " + ", ".join(missing)
            + ". Pastikan file ada di folder `foto profile/` dan nama filenya memuat nama anggota."
        )
=======
""",
        unsafe_allow_html=True,
    )
    cols = st.columns(2)
    for idx, m in enumerate(MEMBERS):
        with cols[idx % 2]:
            st.markdown(
                f"""
            <div class="glass-panel">
                <span class="hero-badge">{m['role']}</span>
                <h3 style="margin:6px 0 2px 0;color:#fff;">{m['name']}</h3>
                <p style="margin:0 0 8px 0;color:#a5f3fc;font-weight:700;">NIM {m['nim']}</p>
                <p style="margin:0;color:#e6fffa;">{m['job']}</p>
            </div>
            """,
                unsafe_allow_html=True,
            )
>>>>>>> 0c5c70d (update visualisasi page_visualisasi dan materi bi.csv)


# ==========================================
# 8. SIDEBAR & NAVIGASI
# ==========================================
with st.sidebar:
    st.markdown(
        """
    <div class="cube-scene">
        <div class="cube">
            <div class="cube-face front">Kurs BI</div>
            <div class="cube-face back">IDR</div>
            <div class="cube-face right">Buy/Sell</div>
            <div class="cube-face left">Kel. B</div>
            <div class="cube-face top">ELA6105</div>
            <div class="cube-face bottom">Valas</div>
        </div>
    </div>
    <div style="text-align:center; margin-bottom: 15px;">
        <h3 style="margin:0; font-weight:800; color:#00f5a0;">Kelompok B</h3>
        <p style="font-size:0.82rem; color:#ffffff; margin:4px 0 0 0;">Nilai Tukar / Kurs Transaksi • ELA6105</p>
    </div>
    """,
        unsafe_allow_html=True,
    )

pages = [
    st.Page(page_home, title="Home", default=True),
    st.Page(page_data, title="Data"),
    st.Page(page_visualisasi, title="Visualisasi"),
    st.Page(page_profil, title="Profil"),
]
pg = st.navigation(pages, position="sidebar", expanded=True)
pg.run()