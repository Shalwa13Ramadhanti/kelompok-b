#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# Updated for page1.py with bi.csv - Kelompok 007
# Distributed under terms of the MIT license.

"""
Halaman 1 (Home) - Dashboard Kurs Transaksi Bank Indonesia (bi.csv)
Kelompok 007 | ELA6105
"""

import os
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go


# ==========================================
# 1. STYLE 3D & FRESH GRADIENT (PAGE 1)
# ==========================================
def inject_page1_styles():
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&display=swap');

        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', sans-serif;
        }

        .stApp {
            background: linear-gradient(135deg, #0b132b 0%, #0f2027 35%, #114b5f 70%, #028090 100%);
            background-attachment: fixed;
            color: #f0f9ff;
        }

        .hero-3d {
            background: linear-gradient(135deg, rgba(17, 153, 142, 0.25) 0%, rgba(56, 239, 125, 0.12) 50%, rgba(0, 210, 255, 0.2) 100%);
            border: 1px solid rgba(255, 255, 255, 0.22);
            border-radius: 24px;
            padding: 2rem 2.4rem;
            margin-bottom: 1.6rem;
            backdrop-filter: blur(16px);
            box-shadow:
                0 20px 40px rgba(0, 0, 0, 0.35),
                inset 0 1px 0 rgba(255, 255, 255, 0.4),
                0 0 30px rgba(56, 239, 125, 0.15);
            transform: perspective(1000px) rotateX(1deg);
            transition: transform 0.4s ease, box-shadow 0.4s ease;
        }

        .hero-3d:hover {
            transform: perspective(1000px) rotateX(0deg) translateY(-4px);
            box-shadow:
                0 28px 50px rgba(0, 0, 0, 0.45),
                0 0 40px rgba(0, 210, 255, 0.3);
        }

        .hero-badge {
            display: inline-block;
            padding: 6px 14px;
            border-radius: 50px;
            background: linear-gradient(90deg, #00f5a0, #00d9f5);
            color: #06283d;
            font-weight: 800;
            font-size: 0.78rem;
            letter-spacing: 1.1px;
            text-transform: uppercase;
            margin-bottom: 0.75rem;
            box-shadow: 0 4px 15px rgba(0, 245, 160, 0.35);
        }

        .hero-title {
            font-size: 2.35rem;
            font-weight: 800;
            margin: 0;
            background: linear-gradient(90deg, #ffffff 0%, #a5f3fc 50%, #6ee7b7 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            line-height: 1.15;
        }

        .hero-subtitle {
            color: #cbd5e1;
            font-size: 1rem;
            margin-top: 0.55rem;
            margin-bottom: 0;
        }

        .card-3d {
            background: linear-gradient(145deg, rgba(255, 255, 255, 0.12), rgba(255, 255, 255, 0.04));
            border: 1px solid rgba(255, 255, 255, 0.18);
            border-radius: 20px;
            padding: 1.35rem 1.45rem;
            backdrop-filter: blur(12px);
            box-shadow:
                0 12px 24px rgba(0, 0, 0, 0.3),
                inset 0 1px 1px rgba(255, 255, 255, 0.3);
            transform: perspective(800px) rotateY(-2deg) rotateX(2deg);
            transition: all 0.35s cubic-bezier(0.25, 0.8, 0.25, 1);
            height: 100%;
        }

        .card-3d:hover {
            transform: perspective(800px) rotateY(0deg) rotateX(0deg) translateY(-7px) scale(1.02);
            border-color: rgba(0, 245, 160, 0.6);
            box-shadow:
                0 22px 35px rgba(0, 0, 0, 0.45),
                0 0 22px rgba(0, 245, 160, 0.25);
        }

        .card-label {
            font-size: 0.8rem;
            font-weight: 600;
            color: #94a3b8;
            text-transform: uppercase;
            letter-spacing: 0.8px;
        }

        .card-value {
            font-size: 1.8rem;
            font-weight: 800;
            margin: 0.3rem 0;
            background: linear-gradient(90deg, #00f5a0, #00d9f5);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .card-delta {
            font-size: 0.83rem;
            font-weight: 600;
            padding: 3px 10px;
            border-radius: 12px;
            display: inline-block;
        }

        .delta-up { background: rgba(251, 113, 133, 0.22); color: #fda4af; }
        .delta-stable { background: rgba(56, 239, 125, 0.2); color: #6ee7b7; }
        .delta-down { background: rgba(56, 189, 248, 0.22); color: #7dd3fc; }

        .glass-panel {
            background: rgba(255, 255, 255, 0.06);
            border: 1px solid rgba(255, 255, 255, 0.14);
            border-radius: 20px;
            padding: 1.45rem;
            backdrop-filter: blur(12px);
            box-shadow: 0 12px 30px rgba(0, 0, 0, 0.25);
            margin-bottom: 1.2rem;
        }
    </style>
    """, unsafe_allow_html=True)


# ==========================================
# 2. FUNGSI MUAT & OLAH DATA bi.csv
# ==========================================
@st.cache_data
def load_bi_data(csv_path="bi.csv", uploaded_bytes=None):
    if uploaded_bytes is not None:
        raw = pd.read_csv(uploaded_bytes)
    else:
        candidates = [
            csv_path,
            os.path.join(os.path.dirname(__file__), "bi.csv"),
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
    piv["year"] = piv["date_dt"].dt.year
    piv["mid"] = (piv["buy"] + piv["sell"]) / 2.0
    piv["spread"] = piv["sell"] - piv["buy"]
    piv["spread_pct"] = np.where(piv["mid"] > 0, (piv["spread"] / piv["mid"]) * 100.0, 0.0)
    piv = piv.sort_values(["base", "date_dt"]).reset_index(drop=True)
    piv["daily_return_pct"] = piv.groupby("base")["mid"].pct_change() * 100.0
    return piv


# ==========================================
# 3. RENDER HALAMAN HOME (PAGE 1)
# ==========================================
def render_page1():
    inject_page1_styles()

    with st.sidebar:
        st.markdown("### 📂 Sumber Data `bi.csv`")
        uploaded_file = st.file_uploader(
            "Upload ulang `bi.csv` jika diperlukan",
            type=["csv"],
            key="page1_upload_bi"
        )

    df = load_bi_data("bi.csv", uploaded_file)

    st.markdown("""
    <div class="hero-3d">
        <span class="hero-badge">⚡ 3D BI Exchange Rate Intelligence</span>
        <h1 class="hero-title">Dashboard Kurs Transaksi Bank Indonesia</h1>
        <p class="hero-subtitle">Ringkasan data aktual <b>bi.csv</b>, simulasi konversi jual-beli, profil statistik historis, tren Moving Average, dan perbandingan lintas mata uang terhadap IDR.</p>
    </div>
    """, unsafe_allow_html=True)

    if df.empty:
        st.warning(
            "File `bi.csv` belum ditemukan di folder proyek. Silakan letakkan `bi.csv` di folder yang sama dengan `page1.py` "
            "atau unggah file `bi.csv` melalui panel di sebelah kiri."
        )
        return

    currencies = sorted(df["base"].unique().tolist())
    default_idx = currencies.index("USD") if "USD" in currencies else 0

    col_sel1, col_sel2 = st.columns([1.3, 1])
    with col_sel1:
        selected_curr = st.selectbox(
            "Pilih Mata Uang (Base / IDR):",
            options=currencies,
            index=default_idx,
            key="p1_curr_select"
        )

    sub_all = df[df["base"] == selected_curr].sort_values("date_dt").reset_index(drop=True)
    avail_dates = sub_all["date"].tolist()

    with col_sel2:
        ref_date = st.selectbox(
            "Pilih Tanggal Snapshot Acuan:",
            options=avail_dates,
            index=len(avail_dates) - 1,
            key="p1_date_select"
        )

    pos = sub_all.index[sub_all["date"] == ref_date][0]
    latest = sub_all.loc[pos]
    prev = sub_all.loc[pos - 1] if pos > 0 else latest
    first_row = sub_all.iloc[0]

    diff_mid = latest["mid"] - prev["mid"]
    pct_mid = (diff_mid / prev["mid"] * 100.0) if prev["mid"] else 0.0
    delta_label = f"{diff_mid:+,.2f} IDR ({pct_mid:+.2f}%)"
    delta_class = "delta-up" if diff_mid > 0 else ("delta-down" if diff_mid < 0 else "delta-stable")

    cum_change_pct = ((latest["mid"] - first_row["mid"]) / first_row["mid"] * 100.0) if first_row["mid"] else 0.0

    # --- Kartu Metrik 3D ---
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f"""
        <div class="card-3d">
            <div class="card-label">Kurs Tengah ({selected_curr}/IDR)</div>
            <div class="card-value">{latest['mid']:,.2f}</div>
            <span class="card-delta {delta_class}">{delta_label} vs hari sblm</span>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class="card-3d">
            <div class="card-label">Kurs Beli (Buy)</div>
            <div class="card-value">{latest['buy']:,.2f}</div>
            <span class="card-delta delta-stable">Tanggal: {latest['date']}</span>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown(f"""
        <div class="card-3d">
            <div class="card-label">Kurs Jual (Sell)</div>
            <div class="card-value">{latest['sell']:,.2f}</div>
            <span class="card-delta delta-down">Perubahan s.d. awal: {cum_change_pct:+.2f}%</span>
        </div>
        """, unsafe_allow_html=True)
    with c4:
        st.markdown(f"""
        <div class="card-3d">
            <div class="card-label">Spread Jual-Beli</div>
            <div class="card-value">{latest['spread']:,.2f}</div>
            <span class="card-delta delta-stable">Lebar spread: {latest['spread_pct']:.2f}%</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # --- Kalkulator Konversi + Statistik Historis Aktual ---
    col_calc, col_stats = st.columns([1.15, 1])

    with col_calc:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader(f"🧮 Kalkulator Simulasi Kurs ({latest['date']})")
        mode_calc = st.radio(
            "Jenis Simulasi Transaksi:",
            [
                f"{selected_curr} → IDR (Menggunakan Kurs Buy: {latest['buy']:,.2f})",
                f"IDR → {selected_curr} (Menggunakan Kurs Sell: {latest['sell']:,.2f})"
            ],
            key="p1_calc_mode"
        )
        if mode_calc.startswith(f"{selected_curr} → IDR"):
            jumlah_valas = st.number_input(
                f"Nominal {selected_curr}:",
                min_value=0.0,
                value=100.0,
                step=50.0,
                key="p1_amt_valas"
            )
            hasil_idr = jumlah_valas * latest["buy"]
            st.markdown(f"""
            <div style="margin-top:0.8rem; padding:1rem; border-radius:14px; background:rgba(0,245,160,0.12); border:1px solid rgba(0,245,160,0.35);">
                <div style="font-size:0.85rem; color:#a5f3fc;">Estimasi Nilai Rupiah (Buy):</div>
                <div style="font-size:1.65rem; font-weight:800; color:#00f5a0;">Rp {hasil_idr:,.2f}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            jumlah_idr = st.number_input(
                "Nominal Rupiah (IDR):",
                min_value=0.0,
                value=10_000_000.0,
                step=500_000.0,
                key="p1_amt_idr"
            )
            hasil_valas = (jumlah_idr / latest["sell"]) if latest["sell"] > 0 else 0.0
            st.markdown(f"""
            <div style="margin-top:0.8rem; padding:1rem; border-radius:14px; background:rgba(0,217,245,0.12); border:1px solid rgba(0,217,245,0.35);">
                <div style="font-size:0.85rem; color:#a5f3fc;">Estimasi Perolehan {selected_curr} (Sell):</div>
                <div style="font-size:1.65rem; font-weight:800; color:#7dd3fc;">{hasil_valas:,.4f} {selected_curr}</div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_stats:
        min_mid = sub_all["mid"].min()
        max_mid = sub_all["mid"].max()
        mean_mid = sub_all["mid"].mean()
        med_mid = sub_all["mid"].median()
        std_mid = sub_all["mid"].std()

        valid_ret = sub_all.dropna(subset=["daily_return_pct"])
        max_jump = valid_ret.loc[valid_ret["daily_return_pct"].idxmax()] if not valid_ret.empty else None
        max_drop = valid_ret.loc[valid_ret["daily_return_pct"].idxmin()] if not valid_ret.empty else None

        jump_str = f"{max_jump['daily_return_pct']:+.2f}% ({max_jump['date']})" if max_jump is not None else "-"
        drop_str = f"{max_drop['daily_return_pct']:+.2f}% ({max_drop['date']})" if max_drop is not None else "-"

        st.markdown(f"""
        <div class="glass-panel" style="height:100%;">
            <h3>📌 Statistik Historis {selected_curr}/IDR</h3>
            <p style="color:#94a3b8; font-size:0.85rem; margin-top:-6px;">
                Rentang {sub_all['date'].min()} s.d. {sub_all['date'].max()} ({len(sub_all):,} hari data)
            </p>
            <ul style="color:#e2e8f0; line-height:1.75; padding-left:1.1rem; margin-bottom:0;">
                <li><b>Rata-rata & Median Mid:</b> {mean_mid:,.2f} IDR (Median: {med_mid:,.2f} IDR)</li>
                <li><b>Rentang Min – Maks:</b> {min_mid:,.2f} – {max_mid:,.2f} IDR</li>
                <li><b>Standar Deviasi Mid:</b> {std_mid:,.2f} IDR</li>
                <li><b>Kenaikan Harian Terbesar:</b> <span style="color:#fda4af;">{jump_str}</span></li>
                <li><b>Penurunan Harian Terdalam:</b> <span style="color:#7dd3fc;">{drop_str}</span></li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    # --- Gauge Posisi + Grafik Tren & MA-30 ---
    col_g, col_t = st.columns([1.05, 1.2])

    with col_g:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader(f"🧭 Posisi {selected_curr}/IDR vs Rata-rata")
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=float(latest["mid"]),
            delta={
                "reference": float(mean_mid),
                "valueformat": ",.2f",
                "increasing": {"color": "#fb7185"},
                "decreasing": {"color": "#00f5a0"}
            },
            number={"valueformat": ",.2f", "font": {"color": "#ffffff", "size": 34}},
            title={"text": f"Rata-rata Historis: {mean_mid:,.2f}", "font": {"color": "#cbd5e1", "size": 14}},
            gauge={
                "axis": {"range": [float(min_mid), float(max_mid)], "tickcolor": "#ffffff"},
                "bar": {"color": "#00f5a0", "thickness": 0.35},
                "bgcolor": "rgba(255,255,255,0.08)",
                "borderwidth": 1,
                "bordercolor": "rgba(255,255,255,0.25)",
                "steps": [
                    {"range": [float(min_mid), float(min_mid + (max_mid - min_mid) / 3)], "color": "rgba(56, 189, 248, 0.35)"},
                    {"range": [float(min_mid + (max_mid - min_mid) / 3), float(min_mid + 2 * (max_mid - min_mid) / 3)], "color": "rgba(0, 245, 160, 0.35)"},
                    {"range": [float(min_mid + 2 * (max_mid - min_mid) / 3), float(max_mid)], "color": "rgba(251, 113, 133, 0.35)"}
                ],
                "threshold": {"line": {"color": "#ffffff", "width": 4}, "thickness": 0.75, "value": float(mean_mid)}
            }
        ))
        fig_gauge.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font={"color": "#ffffff"},
            height=290,
            margin=dict(l=20, r=20, t=35, b=15)
        )
        st.plotly_chart(fig_gauge, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_t:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader(f"📉 Tren Kurs Tengah & MA-30 Hari ({selected_curr}/IDR)")
        plot_df = sub_all.copy()
        plot_df["ma30"] = plot_df["mid"].rolling(30, min_periods=5).mean()

        fig_line = go.Figure()
        fig_line.add_trace(go.Scatter(
            x=plot_df["date_dt"], y=plot_df["mid"],
            mode="lines", name="Kurs Tengah (Mid)",
            line=dict(color="#00d9f5", width=2)
        ))
        fig_line.add_trace(go.Scatter(
            x=plot_df["date_dt"], y=plot_df["ma30"],
            mode="lines", name="MA-30 Hari",
            line=dict(color="#00f5a0", width=2.4, dash="dot")
        ))
        fig_line.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(255,255,255,0.03)",
            font={"color": "#e2e8f0"},
            xaxis=dict(title="Tanggal", gridcolor="rgba(255,255,255,0.1)"),
            yaxis=dict(title="IDR", gridcolor="rgba(255,255,255,0.1)"),
            hovermode="x unified",
            height=290,
            margin=dict(l=15, r=15, t=20, b=15),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig_line, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # --- Snapshot Lintas Mata Uang pada Tanggal Terakhir ---
    last_date_global = df["date"].max()
    snap = df[df["date"] == last_date_global][["base", "buy", "sell", "mid", "spread", "spread_pct"]].sort_values("mid", ascending=False).reset_index(drop=True)

    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.subheader(f"🌐 Snapshot Seluruh Mata Uang per Tanggal {last_date_global}")
    st.dataframe(
        snap.style.format({
            "buy": "{:,.2f}",
            "sell": "{:,.2f}",
            "mid": "{:,.2f}",
            "spread": "{:,.2f}",
            "spread_pct": "{:.2f}%"
        }),
        use_container_width=True,
        height=300
    )
    st.markdown("""
    <p style="color:#cbd5e1; font-size:0.9rem; margin-top:0.85rem; margin-bottom:0;">
        <b>Konteks Ekonomi & Kebijakan Moneter:</b> Data <code>bi.csv</code> merekam kurs jual-beli harian terhadap IDR sehingga dapat dipakai untuk memantau stabilitas nilai tukar, lebar <i>spread</i>, dan volatilitas harian yang berkaitan dengan transmisi kebijakan moneter dan tekanan inflasi impor.
    </p>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)


render_page1()