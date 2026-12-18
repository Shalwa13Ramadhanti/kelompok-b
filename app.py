#!/usr/bin/env python3
# -*- coding: utf-8 -*-
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# Aplikasi Streamlit Interaktif - Analisis Nilai Tukar / Kurs Transaksi BI (ELA6105)
# Kelompok B
# Distributed under terms of the MIT license.

import os
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import streamlit as st


# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================
st.set_page_config(
    page_title="Nilai Tukar / Kurs Transaksi BI | Kelompok B",
    page_icon="💱",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. CUSTOM CSS & FRESH GRADIENT THEME
# ==========================================
def page_data():
    st.markdown("""
    <div class="hero-box" style="padding: 1.5rem 2rem;">
        <h2 class="hero-title" style="font-size:2rem;">Eksplorasi Data Nilai Tukar / Kurs Transaksi</h2>
        <p class="hero-subtitle">Filter, tinjau, dan unduh dataset nilai tukar harian (Buy, Sell, Mid, dan Spread) dari <b>bi.csv</b>.</p>
    </div>
    """, unsafe_allow_html=True)

    if bi_df.empty:
        st.warning("File `bi.csv` belum ditemukan.")
        return

    all_curr = sorted(bi_df["base"].unique().tolist())
    all_years = sorted(bi_df["tahun"].unique().tolist())

    c_f1, c_f2 = st.columns([1, 1.5])
    with c_f1:
        curr_sel = st.selectbox("Pilih Mata Uang (Base):", all_curr, index=all_curr.index("USD") if "USD" in all_curr else 0, key="data_curr")
    with c_f2:
        tahun_pilihan = st.multiselect(
            "Filter Berdasarkan Tahun:",
            options=all_years,
            default=all_years[-3:] if len(all_years) >= 3 else all_years,
            key="data_years"
        )

    df_filtered = bi_df[
        (bi_df["base"] == curr_sel) & (bi_df["tahun"].isin(tahun_pilihan))
    ].sort_values("date_dt", ascending=False).copy()

    max_mid_txt = f"{df_filtered['mid'].max():,.2f}" if not df_filtered.empty else "-"
    min_mid_txt = f"{df_filtered['mid'].min():,.2f}" if not df_filtered.empty else "-"

    c_m1, c_m2, c_m3 = st.columns(3)
    with c_m1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="card-label">Jumlah Observasi</div>
            <div class="card-value">{len(df_filtered):,} Hari</div>
        </div>
        """, unsafe_allow_html=True)
    with c_m2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="card-label">Kurs Tengah Tertinggi ({curr_sel})</div>
            <div class="card-value">{max_mid_txt}</div>
        </div>
        """, unsafe_allow_html=True)
    with c_m3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="card-label">Kurs Tengah Terendah ({curr_sel})</div>
            <div class="card-value">{min_mid_txt}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    show_cols = ["date", "base", "quote", "buy", "sell", "mid", "spread", "spread_pct", "daily_return_pct"]
    st.dataframe(
        df_filtered[show_cols],
        width="stretch",
        height=400
    )
    st.markdown('</div>', unsafe_allow_html=True)

    csv_bytes = df_filtered[show_cols].to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Unduh Data (CSV)",
        data=csv_bytes,
        file_name=f"kurs_transaksi_{curr_sel.lower()}_kelompok_b.csv",
        mime="text/csv"
    )
# ==========================================
# 3. LOAD DATA KURS TRANSAKSI BI (bi.csv)
# ==========================================
@st.cache_data
def load_bi_exchange_data(csv_path="bi.csv"):
    base_dir = os.path.dirname(__file__) if "__file__" in globals() else os.getcwd()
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
        aggfunc="first"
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
# 4. SIDEBAR BRANDING DENGAN KOTAK BERPUTAR
# ==========================================
with st.sidebar:
    st.markdown("""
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
    """, unsafe_allow_html=True)


# ==========================================
# 5. HALAMAN 1: HOME
# ==========================================
def page_home():
    st.markdown("""
    <div class="hero-box">
        <span class="hero-badge">Nilai Tukar / Kurs Transaksi Bank Indonesia</span>
        <h1 class="hero-title">Analisis Nilai Tukar / Kurs Transaksi BI</h1>
        <p class="hero-subtitle">Eksplorasi pergerakan nilai tukar harian (Buy, Sell, dan Mid) terhadap Rupiah dari data <b>bi.csv</b>, simulasi transaksi, tren MA-30, serta stabilitas kurs untuk <b>Kelompok B</b>.</p>
    </div>
    """, unsafe_allow_html=True)

    if bi_df.empty:
        st.warning("File `bi.csv` belum ditemukan di folder proyek. Pastikan `bi.csv` berada satu folder dengan `app.py` dan sudah di-push ke GitHub.")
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
    delta_label = "Stabil" if delta_mid == 0 else (f"▲ {delta_mid:+,.2f} ({delta_pct:+.2f}%)" if delta_mid > 0 else f"▼ {delta_mid:,.2f} ({delta_pct:.2f}%)")
    delta_class = "delta-stable" if delta_mid == 0 else ("delta-up" if delta_mid > 0 else "delta-down")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="card-label">Kurs Tengah ({curr}/IDR)</div>
            <div class="card-value">{latest['mid']:,.2f}</div>
            <span class="card-delta {delta_class}">{delta_label} vs hari sblm</span>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="card-label">Kurs Beli (Buy)</div>
            <div class="card-value">{latest['buy']:,.2f}</div>
            <span class="card-delta delta-stable">Tanggal: {latest['date']}</span>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="card-label">Kurs Jual (Sell)</div>
            <div class="card-value">{latest['sell']:,.2f}</div>
            <span class="card-delta delta-up">Selisih Buy-Sell: {latest['spread']:,.2f}</span>
        </div>
        """, unsafe_allow_html=True)
    with c4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="card-label">Spread Jual-Beli (%)</div>
            <div class="card-value">{latest['spread_pct']:.2f}%</div>
            <span class="card-delta delta-down">Periode {sub['date'].min()} – {sub['date'].max()}</span>
        </div>
        """, unsafe_allow_html=True)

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
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=float(latest["mid"]),
            delta={
                "reference": float(ref_hist["mid"]),
                "valueformat": ",.2f",
                "increasing": {"color": "#fb7185"},
                "decreasing": {"color": "#00f5a0"}
            },
            number={"valueformat": ",.2f", "font": {"color": "#ffffff", "size": 36}},
            title={"text": f"Posisi vs Rata-rata Historis ({mean_val:,.2f} IDR)", "font": {"color": "#ffffff", "size": 15}},
            gauge={
                "axis": {"range": [min_val, max_val], "tickcolor": "#ffffff"},
                "bar": {"color": "#00f5a0", "thickness": 0.35},
                "bgcolor": "rgba(255,255,255,0.08)",
                "borderwidth": 1,
                "bordercolor": "rgba(255,255,255,0.25)",
                "steps": [
                    {"range": [min_val, low_band], "color": "rgba(56, 189, 248, 0.35)"},
                    {"range": [low_band, high_band], "color": "rgba(0, 245, 160, 0.35)"},
                    {"range": [high_band, max_val], "color": "rgba(251, 113, 133, 0.35)"}
                ],
                "threshold": {"line": {"color": "#ffffff", "width": 4}, "thickness": 0.75, "value": mean_val}
            }
        ))
        fig_gauge.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font={"color": "#ffffff"},
            height=300,
            margin=dict(l=20, r=20, t=40, b=20)
        )
        st.plotly_chart(fig_gauge, width="stretch")
        st.markdown('</div>', unsafe_allow_html=True)

    with col_right:
        st.markdown(f"""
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
        """, unsafe_allow_html=True)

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
                f"IDR → {curr} (Kurs Sell: {latest['sell']:,.2f})"
            ],
            key="home_sim_dir"
        )
        if arah.startswith(f"{curr} → IDR"):
            nom_valas = st.number_input(f"Jumlah {curr}:", min_value=0.0, value=100.0, step=50.0, key="home_nom_valas")
            st.markdown(f"""
            <div style="margin-top:0.7rem; padding:0.9rem 1.1rem; border-radius:14px; background:rgba(0,245,160,0.16); border:1px solid rgba(0,245,160,0.5);">
                <div style="font-size:0.85rem; color:#ffffff;">Estimasi Penerimaan Rupiah:</div>
                <div style="font-size:1.55rem; font-weight:800; color:#ffffff;">Rp {nom_valas * latest['buy']:,.2f}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            nom_idr = st.number_input("Jumlah Rupiah (IDR):", min_value=0.0, value=10_000_000.0, step=500_000.0, key="home_nom_idr")
            perolehan = (nom_idr / latest["sell"]) if latest["sell"] > 0 else 0.0
            st.markdown(f"""
            <div style="margin-top:0.7rem; padding:0.9rem 1.1rem; border-radius:14px; background:rgba(0,217,245,0.16); border:1px solid rgba(0,217,245,0.5);">
                <div style="font-size:0.85rem; color:#ffffff;">Estimasi Perolehan Valas:</div>
                <div style="font-size:1.55rem; font-weight:800; color:#ffffff;">{perolehan:,.4f} {curr}</div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_stat:
        st.markdown(f"""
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
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.subheader(f"Tren Kurs Tengah & Moving Average 30 Hari ({curr}/IDR)")
    trend_df = sub.copy()
    trend_df["ma30"] = trend_df["mid"].rolling(30, min_periods=5).mean()

    fig_trend = go.Figure()
    fig_trend.add_trace(go.Scatter(
        x=trend_df["date_dt"], y=trend_df["mid"],
        mode="lines", name="Kurs Tengah (Mid)",
        line=dict(color="#00d9f5", width=2)
    ))
    fig_trend.add_trace(go.Scatter(
        x=trend_df["date_dt"], y=trend_df["ma30"],
        mode="lines", name="MA-30 Hari",
        line=dict(color="#00f5a0", width=2.4, dash="dot")
    ))
    fig_trend.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.03)",
        font={"color": "#ffffff"},
        xaxis=dict(title="Tanggal", gridcolor="rgba(255,255,255,0.1)"),
        yaxis=dict(title="IDR", gridcolor="rgba(255,255,255,0.1)"),
        hovermode="x unified",
        height=310,
        margin=dict(l=15, r=15, t=20, b=15),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig_trend, width="stretch")
    st.markdown('</div>', unsafe_allow_html=True)


# ==========================================
# 6. HALAMAN 2: DATA & FILTER INTERAKTIF
# ==========================================
def page_data():
    st.markdown("""
    <div class="hero-box" style="padding: 1.5rem 2rem;">
        <h2 class="hero-title" style="font-size:2rem;">Eksplorasi Data Nilai Tukar / Kurs Transaksi</h2>
        <p class="hero-subtitle">Filter, tinjau, dan unduh dataset nilai tukar harian (Buy, Sell, Mid, dan Spread) dari <b>bi.csv</b>.</p>
    </div>
    """, unsafe_allow_html=True)

    if bi_df.empty:
        st.warning("File `bi.csv` belum ditemukan.")
        return

    all_curr = sorted(bi_df["base"].unique().tolist())
    all_years = sorted(bi_df["tahun"].unique().tolist())

    c_f1, c_f2 = st.columns([1, 1.5])
    with c_f1:
        curr_sel = st.selectbox("Pilih Mata Uang (Base):", all_curr, index=all_curr.index("USD") if "USD" in all_curr else 0, key="data_curr")
    with c_f2:
        tahun_pilihan = st.multiselect(
            "Filter Berdasarkan Tahun:",
            options=all_years,
            default=all_years[-3:] if len(all_years) >= 3 else all_years,
            key="data_years"
        )

    df_filtered = bi_df[
        (bi_df["base"] == curr_sel) & (bi_df["tahun"].isin(tahun_pilihan))
    ].sort_values("date_dt", ascending=False).copy()

    col1, col2, col3 = st.columns(3)
    col1.metric("Jumlah Observasi", f"{len(df_filtered):,} Hari")
    col2.metric(f"Kurs Tengah Tertinggi ({curr_sel})", f"{df_filtered['mid'].max():,.2f}" if not df_filtered.empty else "-")
    col3.metric(f"Kurs Tengah Terendah ({curr_sel})", f"{df_filtered['mid'].min():,.2f}" if not df_filtered.empty else "-")

    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    show_cols = ["date", "base", "quote", "buy", "sell", "mid", "spread", "spread_pct", "daily_return_pct"]
    st.dataframe(
        df_filtered[show_cols],
        width="stretch",
        height=400
    )
    st.markdown('</div>', unsafe_allow_html=True)

    csv_bytes = df_filtered[show_cols].to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Unduh Data (CSV)",
        data=csv_bytes,
        file_name=f"kurs_transaksi_{curr_sel.lower()}_kelompok_b.csv",
        mime="text/csv"
    )


# ==========================================
# 7. HALAMAN 3: VISUALISASI INTERAKTIF
# ==========================================
def page_visualisasi():
    st.markdown("""
    <div class="hero-box" style="padding: 1.5rem 2rem;">
        <h2 class="hero-title" style="font-size:2rem;">Visualisasi Nilai Tukar / Kurs Transaksi</h2>
        <p class="hero-subtitle">Analisis pergerakan Buy, Sell, Mid, dan Spread berdasarkan data aktual <b>bi.csv</b> untuk <b>Kelompok B</b>.</p>
    </div>
    """, unsafe_allow_html=True)

    if bi_df.empty:
        st.warning("File `bi.csv` belum ditemukan.")
        return

    currencies = sorted(bi_df["base"].unique().tolist())
    curr = st.selectbox("Pilih Mata Uang (Base):", currencies, index=currencies.index("USD") if "USD" in currencies else 0, key="vis_curr")
    sub = bi_df[bi_df["base"] == curr].sort_values("date_dt").copy()

    tab1, tab2, tab3 = st.tabs(["Kurs Buy, Sell & Mid", "Pergerakan Spread", "Perbandingan Antar Mata Uang"])

    with tab1:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader(f"Pergerakan Kurs Buy, Sell, dan Mid ({curr}/IDR)")
        fig_bms = go.Figure()
        fig_bms.add_trace(go.Scatter(x=sub["date_dt"], y=sub["sell"], mode="lines", name="Sell", line=dict(color="#fda4af", width=1.8)))
        fig_bms.add_trace(go.Scatter(x=sub["date_dt"], y=sub["mid"], mode="lines", name="Mid", line=dict(color="#00f5a0", width=2.2)))
        fig_bms.add_trace(go.Scatter(x=sub["date_dt"], y=sub["buy"], mode="lines", name="Buy", line=dict(color="#7dd3fc", width=1.8)))
        fig_bms.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(255,255,255,0.03)",
            font=dict(color="#ffffff"),
            xaxis=dict(title="Tanggal", gridcolor="rgba(255,255,255,0.1)"),
            yaxis=dict(title="IDR", gridcolor="rgba(255,255,255,0.1)"),
            hovermode="x unified",
            height=450
        )
        st.plotly_chart(fig_bms, width="stretch")
        st.markdown('</div>', unsafe_allow_html=True)

    with tab2:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader(f"Spread Jual-Beli (Sell - Buy) ({curr}/IDR)")
        fig_sp = go.Figure()
        fig_sp.add_trace(go.Scatter(
            x=sub["date_dt"], y=sub["spread"],
            mode="lines", name="Spread (IDR)",
            line=dict(color="#00d9f5", width=2),
            fill="tozeroy", fillcolor="rgba(0, 217, 245, 0.14)"
        ))
        fig_sp.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(255,255,255,0.03)",
            font=dict(color="#ffffff"),
            xaxis=dict(title="Tanggal", gridcolor="rgba(255,255,255,0.1)"),
            yaxis=dict(title="Selisih IDR", gridcolor="rgba(255,255,255,0.1)"),
            hovermode="x unified",
            height=430
        )
        st.plotly_chart(fig_sp, width="stretch")
        st.markdown('</div>', unsafe_allow_html=True)

    with tab3:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader("Perbandingan Kurs Tengah Terbaru Antar Mata Uang")
        latest_all = bi_df.sort_values("date_dt").groupby("base", as_index=False).last()
        top_peers = latest_all[latest_all["base"].isin(["USD", "SGD", "EUR", "GBP", "JPY", "AUD", "CNY", "MYR"])]
        fig_bar = px.bar(
            top_peers, x="base", y="mid",
            color="base", text_auto=",.2f",
            labels={"base": "Mata Uang", "mid": "Kurs Tengah Terakhir (IDR)"}
        )
        fig_bar.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(255,255,255,0.03)",
            font=dict(color="#ffffff"),
            showlegend=False,
            height=430
        )
        st.plotly_chart(fig_bar, width="stretch")
        st.markdown('</div>', unsafe_allow_html=True)


# ==========================================
# 8. HALAMAN 4: PROFIL KELOMPOK B
# ==========================================
def page_profil():
    st.markdown("""
    <div class="hero-box" style="padding: 1.5rem 2rem;">
        <h2 class="hero-title" style="font-size:2rem;">Profil Kelompok B</h2>
        <p class="hero-subtitle">Mata Kuliah ELA6105 — Analisis Nilai Tukar / Kurs Transaksi Bank Indonesia</p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    members = [
        ("Ketua Kelompok", "Anggota 1", "NIM: 064002xxxxxx", "Data Engineering & UI Nilai Tukar"),
        ("Anggota", "Anggota 2", "NIM: 064002xxxxxx", "Analisis Nilai Tukar & Stabilitas"),
        ("Anggota", "Anggota 3", "NIM: 064002xxxxxx", "Visualisasi & Penyajian Data"),
    ]
    for col, (role, name, nim, job) in zip([c1, c2, c3], members):
        with col:
            st.markdown(f"""
            <div class="metric-card" style="text-align:center;">
                <div class="card-label">{role}</div>
                <h3 style="margin:0.4rem 0; color:#ffffff;">{name}</h3>
                <p style="color:#ffffff; font-weight:700; margin:0;">{nim}</p>
                <p style="color:#ffffff; font-size:0.9rem; margin-top:0.5rem;">{job}</p>
            </div>
            """, unsafe_allow_html=True)


# ==========================================
# 9. SISTEM NAVIGASI
# ==========================================
pages = [
    st.Page(page_home, title="Home", default=True),
    st.Page(page_data, title="Data"),
    st.Page(page_visualisasi, title="Visualisasi"),
    st.Page(page_profil, title="Profil"),
]

pg = st.navigation(pages, position="sidebar", expanded=True)
pg.run()