#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# Aplikasi Streamlit Interaktif - Analisis Nilai Tukar / Kurs Transaksi BI (ELA6105)
# Kelompok B
# Distributed under terms of the MIT license.

import base64
import mimetypes
import os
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
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.4);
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

.card-label {
    font-size: 0.82rem;
    font-weight: 700;
    color: #ffffff;
    text-transform: uppercase;
    letter-spacing: 0.8px;
}

.card-value {
    font-size: 1.95rem;
    font-weight: 800;
    margin: 0.35rem 0;
    background: linear-gradient(90deg, #00f5a0, #00d9f5);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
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
# 4. HALAMAN 1: HOME
# ==========================================
def page_home():
    st.markdown(
        """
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
        <div class="metric-card">
            <div class="card-label">Kurs Tengah ({curr}/IDR)</div>
            <div class="card-value">{latest['mid']:,.2f}</div>
            <span class="card-delta {delta_class}">{delta_label} vs hari sblm</span>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f"""
        <div class="metric-card">
            <div class="card-label">Kurs Beli (Buy)</div>
            <div class="card-value">{latest['buy']:,.2f}</div>
            <span class="card-delta delta-stable">Tanggal: {latest['date']}</span>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            f"""
        <div class="metric-card">
            <div class="card-label">Kurs Jual (Sell)</div>
            <div class="card-value">{latest['sell']:,.2f}</div>
            <span class="card-delta delta-up">Selisih Buy-Sell: {latest['spread']:,.2f}</span>
        </div>
        """,
            unsafe_allow_html=True,
        )
    with c4:
        st.markdown(
            f"""
        <div class="metric-card">
            <div class="card-label">Spread Jual-Beli (%)</div>
            <div class="card-value">{latest['spread_pct']:.2f}%</div>
            <span class="card-delta delta-down">Periode {sub['date'].min()} – {sub['date'].max()}</span>
        </div>
        """,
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
                delta={"reference": float(ref_hist["mid"]), "valueformat": ",.2f"},
                number={"valueformat": ",.2f", "font": {"color": "#ffffff", "size": 36}},
                title={"text": f"Posisi vs Rata-rata Historis ({mean_val:,.2f} IDR)", "font": {"color": "#ffffff", "size": 15}},
                gauge={
                    "axis": {"range": [min_val, max_val], "tickcolor": "#ffffff"},
                    "bar": {"color": "#00f5a0", "thickness": 0.35},
                    "bgcolor": "rgba(255,255,255,0.08)",
                    "steps": [
                        {"range": [min_val, low_band], "color": "rgba(56, 189, 248, 0.35)"},
                        {"range": [low_band, high_band], "color": "rgba(0, 245, 160, 0.35)"},
                        {"range": [high_band, max_val], "color": "rgba(251, 113, 133, 0.35)"},
                    ],
                    "threshold": {"line": {"color": "#ffffff", "width": 4}, "thickness": 0.75, "value": mean_val},
                },
            )
        )
        fig_gauge.update_layout(paper_bgcolor="rgba(0,0,0,0)", font={"color": "#ffffff"}, height=300, margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig_gauge, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_right:
        st.markdown(
            f"""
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

    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.subheader(f"Tren Kurs Tengah & Moving Average 30 Hari ({curr}/IDR)")
    trend_df = sub.copy()
    trend_df["ma30"] = trend_df["mid"].rolling(30, min_periods=5).mean()
    fig_trend = go.Figure()
    fig_trend.add_trace(go.Scatter(x=trend_df["date_dt"], y=trend_df["mid"], mode="lines", name="Kurs Tengah (Mid)", line=dict(color="#00d9f5", width=2)))
    fig_trend.add_trace(go.Scatter(x=trend_df["date_dt"], y=trend_df["ma30"], mode="lines", name="MA-30 Hari", line=dict(color="#00f5a0", width=2.4, dash="dot")))
    fig_trend.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.03)",
        font={"color": "#ffffff"},
        xaxis=dict(title="Tanggal", gridcolor="rgba(255,255,255,0.1)"),
        yaxis=dict(title="IDR", gridcolor="rgba(255,255,255,0.1)"),
        hovermode="x unified",
        height=310,
    )
    st.plotly_chart(fig_trend, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)


# ==========================================
# 5. HALAMAN 2: DATA & FILTER INTERAKTIF
# ==========================================
def page_data():
    st.markdown(
        """
    <div class="hero-box" style="padding: 1.5rem 2rem;">
        <h2 class="hero-title" style="font-size:2rem;">Eksplorasi Data Nilai Tukar / Kurs Transaksi</h2>
        <p class="hero-subtitle">Filter, tinjau, dan unduh dataset nilai tukar harian (Buy, Sell, Mid, dan Spread) dari <b>bi.csv</b>.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )

    if bi_df.empty:
        st.warning("File `bi.csv` belum ditemukan.")
        return

    all_curr = sorted(bi_df["base"].unique().tolist())
    all_years = sorted(bi_df["tahun"].unique().tolist())

    c_f1, c_f2 = st.columns([1, 1.5])
    with c_f1:
        curr_sel = st.selectbox("Pilih Mata Uang (Base):", all_curr, index=all_curr.index("USD") if "USD" in all_curr else 0, key="data_curr")
    with c_f2:
        tahun_pilihan = st.multiselect("Filter Berdasarkan Tahun:", options=all_years, default=all_years[-3:] if len(all_years) >= 3 else all_years, key="data_years")

    df_filtered = bi_df[(bi_df["base"] == curr_sel) & (bi_df["tahun"].isin(tahun_pilihan))].sort_values("date_dt", ascending=False).copy()

    col1, col2, col3 = st.columns(3)
    col1.metric("Jumlah Observasi", f"{len(df_filtered):,} Hari")
    col2.metric(f"Kurs Tengah Tertinggi ({curr_sel})", f"{df_filtered['mid'].max():,.2f}" if not df_filtered.empty else "-")
    col3.metric(f"Kurs Tengah Terendah ({curr_sel})", f"{df_filtered['mid'].min():,.2f}" if not df_filtered.empty else "-")

    show_cols = ["date", "base", "quote", "buy", "sell", "mid", "spread", "spread_pct", "daily_return_pct"]
    st.dataframe(df_filtered[show_cols], use_container_width=True, height=400)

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
    """Halaman visualisasi interaktif berdasarkan dataset kurs transaksi BI."""

    st.markdown(
        """
        <style>
        .vis-kpi {
            background: linear-gradient(145deg, rgba(255,255,255,.13), rgba(255,255,255,.045));
            border: 1px solid rgba(255,255,255,.20);
            border-radius: 18px;
            padding: 1rem 1.05rem;
            min-height: 118px;
            box-shadow: 0 10px 24px rgba(0,0,0,.18);
        }
        .vis-kpi-label {
            color: #b8e9ee;
            font-size: .72rem;
            font-weight: 700;
            letter-spacing: .06em;
            text-transform: uppercase;
            line-height: 1.45;
            min-height: 2.1em;
        }
        .vis-kpi-value {
            color: #00f5a0;
            font-size: clamp(1.15rem, 2vw, 1.65rem);
            font-weight: 800;
            margin-top: .45rem;
            overflow-wrap: anywhere;
        }
        .vis-note {
            background: rgba(0,245,160,.075);
            border-left: 4px solid #00f5a0;
            border-radius: 10px;
            padding: 1rem 1.15rem;
            margin-top: .9rem;
            color: #f4ffff;
            line-height: 1.65;
            font-size: .92rem;
        }
        div[data-testid="stTabs"] button {
            font-weight: 700;
        }
        @media (max-width: 900px) {
            .vis-kpi { min-height: 105px; padding: .85rem; }
            .vis-kpi-value { font-size: 1.15rem; }
        }
        </style>
        <div class="hero-box" style="padding:1.6rem 2rem;">
            <span class="hero-badge">Dashboard Interaktif • Kelompok B</span>
            <h2 class="hero-title" style="font-size:2rem;">Visualisasi Nilai Tukar / Kurs Transaksi</h2>
            <p class="hero-subtitle">
                Analisis pergerakan kurs Buy, Sell, Mid, dan Spread berdasarkan data aktual
                <b>bi.csv</b> untuk melihat tren nilai tukar terhadap Rupiah.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if bi_df.empty:
        st.error("Data belum dapat dimuat. Pastikan file bi.csv berada satu folder dengan file Python utama.")
        return

    # Siapkan data dan pastikan kolom turunan tersedia.
    df_vis = bi_df.copy()
    df_vis["date_dt"] = pd.to_datetime(df_vis["date_dt"], errors="coerce")
    for col in ["buy", "sell", "mid", "spread", "spread_pct"]:
        if col in df_vis.columns:
            df_vis[col] = pd.to_numeric(df_vis[col], errors="coerce")

    df_vis = df_vis.dropna(subset=["date_dt", "base", "buy", "sell", "mid"]).copy()
    if df_vis.empty:
        st.warning("Tidak ada observasi valid yang dapat divisualisasikan.")
        return

    df_vis["tahun"] = df_vis["date_dt"].dt.year
    if "spread" not in df_vis.columns:
        df_vis["spread"] = df_vis["sell"] - df_vis["buy"]
    if "spread_pct" not in df_vis.columns:
        df_vis["spread_pct"] = np.where(
            df_vis["mid"] != 0, df_vis["spread"] / df_vis["mid"] * 100, np.nan
        )

    currencies = sorted(df_vis["base"].dropna().unique().tolist())
    if not currencies:
        st.warning("Kode mata uang tidak ditemukan dalam dataset.")
        return

    years = sorted(df_vis["tahun"].dropna().astype(int).unique().tolist())

    # Filter utama.
    c_curr, c_year, c_ma = st.columns([1.15, 1.75, 1])
    with c_curr:
        curr = st.selectbox(
            "Pilih Mata Uang (Base):",
            currencies,
            index=currencies.index("USD") if "USD" in currencies else 0,
            key="vis_curr_v2",
        )
    with c_year:
        selected_years = st.multiselect(
            "Filter Tahun:",
            options=years,
            default=[],
            help="Kosongkan pilihan untuk menampilkan seluruh periode data.",
            key="vis_years_v2",
        )
    with c_ma:
        ma_window = st.selectbox(
            "MA (Hari):", [7, 14, 30, 60], index=2, key="vis_ma_v2"
        )

    sub_all = df_vis[df_vis["base"] == curr].sort_values("date_dt").copy()
    sub = (
        sub_all[sub_all["tahun"].isin(selected_years)].copy()
        if selected_years
        else sub_all.copy()
    )

    if sub.empty:
        st.info("Tidak ada data untuk kombinasi mata uang dan tahun yang dipilih.")
        return

    # Hitung indikator berdasarkan data yang sedang ditampilkan.
    sub["ma_mid"] = sub["mid"].rolling(window=ma_window, min_periods=1).mean()
    sub["daily_ret_pct"] = sub["mid"].pct_change() * 100

    latest = sub.iloc[-1]
    mean_mid = float(sub["mid"].mean())
    mean_spread = float(sub["spread"].mean())
    avg_spread_pct = float(sub["spread_pct"].mean())
    daily_vol = (
        float(sub["daily_ret_pct"].std())
        if sub["daily_ret_pct"].notna().sum() > 1
        else 0.0
    )

    # Kartu ringkasan.
    k1, k2, k3, k4 = st.columns(4)
    cards = [
        (k1, f"Kurs Tengah Terakhir ({curr}/IDR)", f"{latest['mid']:,.2f}"),
        (k2, "Rata-rata Kurs Tengah", f"{mean_mid:,.2f}"),
        (k3, "Rata-rata Spread", f"{mean_spread:,.2f}"),
        (k4, "Volatilitas Harian", f"{daily_vol:.3f}%"),
    ]
    for col, label, value in cards:
        with col:
            st.markdown(
                f"""
                <div class="vis-kpi">
                    <div class="vis-kpi-label">{label}</div>
                    <div class="vis-kpi-value">{value}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.caption(
        f"Periode yang ditampilkan: {sub['date_dt'].min():%d %B %Y} – "
        f"{sub['date_dt'].max():%d %B %Y} • {len(sub):,} observasi"
    )

    tab1, tab2, tab3 = st.tabs(
        ["Kurs Buy, Sell & Mid", "Pergerakan Spread", "Perbandingan Antar Mata Uang"]
    )

    chart_layout = dict(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.035)",
        font=dict(color="#ffffff"),
        xaxis=dict(gridcolor="rgba(255,255,255,.12)", zerolinecolor="rgba(255,255,255,.12)"),
        yaxis=dict(gridcolor="rgba(255,255,255,.12)", zerolinecolor="rgba(255,255,255,.12)"),
        hovermode="x unified",
        margin=dict(l=20, r=20, t=35, b=20),
        legend=dict(orientation="h", y=1.12, x=0),
    )

    with tab1:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader(f"Pergerakan Kurs Buy, Sell, dan Mid ({curr}/IDR)")
        fig_bms = go.Figure()
        fig_bms.add_trace(go.Scatter(
            x=sub["date_dt"], y=sub["sell"], mode="lines", name="Sell",
            line=dict(color="#fda4af", width=1.8)
        ))
        fig_bms.add_trace(go.Scatter(
            x=sub["date_dt"], y=sub["mid"], mode="lines", name="Mid",
            line=dict(color="#00f5a0", width=2.5)
        ))
        fig_bms.add_trace(go.Scatter(
            x=sub["date_dt"], y=sub["buy"], mode="lines", name="Buy",
            line=dict(color="#7dd3fc", width=1.8)
        ))
        fig_bms.add_trace(go.Scatter(
            x=sub["date_dt"], y=sub["ma_mid"], mode="lines",
            name=f"MA-{ma_window} Hari",
            line=dict(color="#e9d5ff", width=2, dash="dot")
        ))
        fig_bms.update_layout(height=440, yaxis_title="Nilai Kurs (IDR)", xaxis_title="Tanggal", **chart_layout)
        st.plotly_chart(fig_bms, use_container_width=True)

        deviation = ((float(latest["mid"]) - mean_mid) / mean_mid * 100) if mean_mid else 0
        st.markdown(
            f"""
            <div class="vis-note">
                <b>Analisis Pergerakan Kurs</b><br>
                Pada <b>{latest['date_dt']:%d %B %Y}</b>, kurs tengah {curr}/IDR tercatat
                sebesar <b>{latest['mid']:,.2f} IDR</b>. Nilai tersebut berada
                <b>{deviation:+.2f}%</b> dibandingkan rata-rata kurs tengah pada periode
                yang dipilih, yaitu <b>{mean_mid:,.2f} IDR</b>.
                <ul>
                    <li><b>Buy</b> menunjukkan kurs beli, sedangkan <b>Sell</b> menunjukkan kurs jual.</li>
                    <li><b>Mid</b> merupakan nilai tengah dari kurs Buy dan Sell.</li>
                    <li><b>MA-{ma_window}</b> membantu melihat arah tren dengan menghaluskan fluktuasi harian.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with tab2:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader(f"Pergerakan Spread Jual-Beli ({curr}/IDR)")
        fig_spread = go.Figure()
        fig_spread.add_trace(go.Scatter(
            x=sub["date_dt"], y=sub["spread"], mode="lines",
            name="Spread (Sell - Buy)", line=dict(color="#00d9f5", width=2.2),
            fill="tozeroy", fillcolor="rgba(0,217,245,.14)"
        ))
        fig_spread.update_layout(
            height=420, xaxis_title="Tanggal", yaxis_title="Spread (IDR)",
            **chart_layout
        )
        st.plotly_chart(fig_spread, use_container_width=True)

        peak_row = sub.loc[sub["spread"].idxmax()]
        st.markdown(
            f"""
            <div class="vis-note">
                <b>Analisis Spread dan Biaya Transaksi</b><br>
                Rata-rata spread pada periode terpilih sebesar <b>{mean_spread:,.2f} IDR</b>
                atau sekitar <b>{avg_spread_pct:.3f}%</b> dari kurs tengah.
                Spread tertinggi tercatat sebesar <b>{peak_row['spread']:,.2f} IDR</b>
                pada <b>{peak_row['date_dt']:%d %B %Y}</b>.
                <ul>
                    <li>Spread dihitung dari selisih kurs Sell dan Buy.</li>
                    <li>Spread yang lebih lebar menunjukkan rentang antara kurs beli dan jual yang lebih besar.</li>
                    <li>Perubahan spread dapat digunakan untuk mengamati perubahan biaya konversi valuta asing.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with tab3:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader("Perbandingan Kurs Tengah Antar Mata Uang")

        compare_source = (
            df_vis[df_vis["tahun"].isin(selected_years)].copy()
            if selected_years
            else df_vis.copy()
        )
        latest_all = (
            compare_source.sort_values("date_dt")
            .groupby("base", as_index=False)
            .tail(1)
            .copy()
        )
        preferred = ["USD", "SGD", "EUR", "GBP", "JPY", "AUD", "CNY", "MYR"]
        comparison = latest_all[latest_all["base"].isin(preferred)].copy()
        if comparison.empty:
            comparison = latest_all.copy()

        comparison = comparison.sort_values("mid", ascending=False)
        fig_comp = px.bar(
            comparison,
            x="base",
            y="mid",
            color="base",
            text="mid",
            labels={"base": "Mata Uang", "mid": "Kurs Tengah (IDR)"},
        )
        fig_comp.update_traces(texttemplate="%{text:,.2f}", textposition="outside")
        fig_comp.update_layout(
            height=430, showlegend=False, xaxis_title="Mata Uang",
            yaxis_title="Kurs Tengah (IDR)", **chart_layout
        )
        st.plotly_chart(fig_comp, use_container_width=True)

        table = comparison[
            ["base", "date_dt", "buy", "sell", "mid", "spread", "spread_pct"]
        ].copy()
        table["date_dt"] = table["date_dt"].dt.strftime("%d-%m-%Y")
        table["spread_pct"] = table["spread_pct"].round(3)
        table.columns = [
            "Mata Uang", "Tanggal Data", "Buy (IDR)", "Sell (IDR)",
            "Mid (IDR)", "Spread (IDR)", "Spread (%)"
        ]
        st.dataframe(table, use_container_width=True, hide_index=True)

        st.markdown(
            """
            <div class="vis-note">
                <b>Catatan Perbandingan Valuta Asing</b><br>
                Perbandingan nominal kurs tengah menunjukkan nilai masing-masing mata uang
                terhadap Rupiah pada tanggal data terakhir yang tersedia dalam periode terpilih.
                Nominal kurs yang lebih tinggi tidak otomatis menunjukkan volatilitas yang lebih tinggi.
                Untuk membaca pergerakan risiko, perhatikan juga perubahan harian dan persentase spread.
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# 7. HALAMAN 4: PROFIL KELOMPOK B
# ==========================================
MEMBERS = [
    {"role": "Ketua Kelompok", "name": "Cheryll Zahra Sofiarossa", "nim": "021002401012", "job": "Koordinator & Analisis Data", "tags": ["Koordinasi", "Analisis", "Data"]},
    {"role": "Anggota", "name": "Putri Shalwa Ramadhanti", "nim": "021002401006", "job": "Pengolahan Dataset & Python", "tags": ["Python", "Dataset", "Pandas"]},
    {"role": "Anggota", "name": "Nayla Syawal Leva Mbolik", "nim": "021002401005", "job": "Visualisasi & Desain UI", "tags": ["Plotly", "UI", "Desain"]},
    {"role": "Anggota", "name": "Arum Salsabila Putri", "nim": "021002405004", "job": "Dokumentasi & Laporan", "tags": ["Dokumentasi", "Laporan", "Riset"]},
]


def page_profil():
    st.markdown(
        """
<div class="hero-box" style="padding:1.5rem 2rem;">
<h2 class="hero-title" style="font-size:2rem;">Profil Kelompok B</h2>
<p class="hero-subtitle">Mata Kuliah ELA6105 — Analisis Nilai Tukar / Kurs Transaksi Bank Indonesia</p>
</div>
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