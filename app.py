#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# Modified for 3D BI-Rate Dashboard Theme - Kelompok 007
# Distributed under terms of the MIT license.

"""
Aplikasi Streamlit 3D Interaktif - Analisis BI-Rate (ELA6105)
Kelompok 007
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px

# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================
st.set_page_config(
    page_title="BI-Rate 3D Analytics | Kelompok 007",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. CUSTOM CSS 3D & FRESH GRADIENT THEME
# ==========================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&display=swap');

    /* Global Font & Fresh Aurora Background */
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    .stApp {
        background: linear-gradient(135deg, #0b132b 0%, #0f2027 35%, #114b5f 70%, #028090 100%);
        background-attachment: fixed;
        color: #f0f9ff;
    }

    /* Sidebar Glassmorphism 3D */
    [data-testid="stSidebar"] {
        background: rgba(11, 19, 43, 0.72) !important;
        backdrop-filter: blur(18px) !important;
        -webkit-backdrop-filter: blur(18px) !important;
        border-right: 1px solid rgba(56, 239, 125, 0.25);
        box-shadow: 6px 0 30px rgba(0, 0, 0, 0.45);
    }

    [data-testid="stSidebar"] * {
        color: #e2e8f0 !important;
    }

    /* 3D Hero Banner */
    .hero-3d {
        background: linear-gradient(135deg, rgba(17, 153, 142, 0.25) 0%, rgba(56, 239, 125, 0.12) 50%, rgba(0, 210, 255, 0.2) 100%);
        border: 1px solid rgba(255, 255, 255, 0.22);
        border-radius: 24px;
        padding: 2.2rem 2.5rem;
        margin-bottom: 1.8rem;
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
        letter-spacing: 1.2px;
        text-transform: uppercase;
        margin-bottom: 0.8rem;
        box-shadow: 0 4px 15px rgba(0, 245, 160, 0.4);
    }

    .hero-title {
        font-size: 2.5rem;
        font-weight: 800;
        margin: 0;
        background: linear-gradient(90deg, #ffffff 0%, #a5f3fc 50%, #6ee7b7 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        line-height: 1.15;
    }

    .hero-subtitle {
        color: #cbd5e1;
        font-size: 1.05rem;
        margin-top: 0.6rem;
        margin-bottom: 0;
    }

    /* 3D Metric Cards (Floating Tilt Effect) */
    .card-3d {
        background: linear-gradient(145deg, rgba(255, 255, 255, 0.12), rgba(255, 255, 255, 0.04));
        border: 1px solid rgba(255, 255, 255, 0.18);
        border-radius: 20px;
        padding: 1.4rem 1.5rem;
        backdrop-filter: blur(12px);
        box-shadow:
            0 12px 24px rgba(0, 0, 0, 0.3),
            inset 0 1px 1px rgba(255, 255, 255, 0.3);
        transform: perspective(800px) rotateY(-2deg) rotateX(2deg);
        transition: all 0.35s cubic-bezier(0.25, 0.8, 0.25, 1);
        height: 100%;
    }

    .card-3d:hover {
        transform: perspective(800px) rotateY(0deg) rotateX(0deg) translateY(-8px) scale(1.02);
        border-color: rgba(0, 245, 160, 0.6);
        box-shadow:
            0 22px 35px rgba(0, 0, 0, 0.45),
            0 0 22px rgba(0, 245, 160, 0.25);
    }

    .card-label {
        font-size: 0.82rem;
        font-weight: 600;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.8px;
    }

    .card-value {
        font-size: 2rem;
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

    .delta-up { background: rgba(251, 113, 133, 0.2); color: #fda4af; }
    .delta-stable { background: rgba(56, 239, 125, 0.2); color: #6ee7b7; }
    .delta-down { background: rgba(56, 189, 248, 0.2); color: #7dd3fc; }

    /* 3D Floating Coin / Cube Animation */
    .cube-scene {
        width: 90px;
        height: 90px;
        perspective: 400px;
        margin: 10px auto 15px auto;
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
        border: 1.5px solid rgba(255, 255, 255, 0.6);
        border-radius: 14px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        font-size: 1rem;
        color: #ffffff;
        box-shadow: 0 0 20px rgba(0, 245, 160, 0.3);
        backdrop-filter: blur(4px);
    }
    .front  { transform: rotateY(0deg) translateZ(45px); }
    .back   { transform: rotateY(180deg) translateZ(45px); }
    .right  { transform: rotateY(90deg) translateZ(45px); }
    .left   { transform: rotateY(-90deg) translateZ(45px); }
    .top    { transform: rotateX(90deg) translateZ(45px); }
    .bottom { transform: rotateX(-90deg) translateZ(45px); }

    @keyframes spinCube {
        0% { transform: rotateX(0deg) rotateY(0deg); }
        100% { transform: rotateX(360deg) rotateY(360deg); }
    }

    /* Info Box */
    .glass-panel {
        background: rgba(255, 255, 255, 0.06);
        border: 1px solid rgba(255, 255, 255, 0.14);
        border-radius: 20px;
        padding: 1.5rem;
        backdrop-filter: blur(12px);
        box-shadow: 0 12px 30px rgba(0, 0, 0, 0.25);
        margin-bottom: 1.2rem;
    }

    /* Hide default Streamlit footer */
    footer { visibility: hidden; }
    .stDataFrame { border-radius: 15px; overflow: hidden; }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. DATASET SIMULASI BI-RATE (2022 - 2026)
# ==========================================
@st.cache_data
def load_bi_rate_data():
    dates = pd.date_range(start="2022-01-01", end="2026-12-01", freq="MS")
    n = len(dates)
    np.random.seed(7)

    # Simulasi tren realistis BI-Rate (3.5% -> 6.25% -> melandai ke 5.25% - 5.50%)
    base_rates = (
        [3.50]*7 + [3.75, 4.25, 4.75, 5.25, 5.50] +             # 2022
        [5.75]*9 + [6.00]*3 +                                    # 2023
        [6.00]*3 + [6.25]*5 + [6.00]*4 +                         # 2024
        [5.75]*4 + [5.50]*4 + [5.25]*4 +                         # 2025
        [5.25]*6 + [5.00]*6                                      # 2026
    )[:n]

    bi_rate = np.array(base_rates)
    inflasi = np.round(np.clip(2.8 + np.sin(np.linspace(0, 6, n)) * 1.4 + np.random.normal(0, 0.2, n), 1.6, 5.9), 2)
    kurs_usd = np.round(14800 + (bi_rate - 3.5) * 420 + np.random.normal(0, 120, n), 0)
    kredit_growth = np.round(np.clip(11.5 - (bi_rate - 4.0) * 1.1 + np.random.normal(0, 0.4, n), 7.2, 13.0), 2)
    deposit_rate = np.round(bi_rate - 0.75, 2)
    lending_rate = np.round(bi_rate + 0.75, 2)

    df = pd.DataFrame({
        "Bulan": dates,
        "Tahun": dates.year,
        "BI_Rate (%)": bi_rate,
        "Deposit_Facility (%)": deposit_rate,
        "Lending_Facility (%)": lending_rate,
        "Inflasi_YoY (%)": inflasi,
        "Kurs_USD_IDR": kurs_usd,
        "Pertumbuhan_Kredit (%)": kredit_growth
    })
    return df

df = load_bi_rate_data()

# ==========================================
# 4. SIDEBAR BRANDING DENGAN KUBUS 3D
# ==========================================
with st.sidebar:
    st.markdown("""
    <div class="cube-scene">
        <div class="cube">
            <div class="cube-face front">BI-Rate</div>
            <div class="cube-face back">5.00%</div>
            <div class="cube-face right">IDR</div>
            <div class="cube-face left">007</div>
            <div class="cube-face top">ELA</div>
            <div class="cube-face bottom">3D</div>
        </div>
    </div>
    <div style="text-align:center; margin-bottom: 15px;">
        <h3 style="margin:0; font-weight:800; background: linear-gradient(90deg, #00f5a0, #00d9f5); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Kelompok 007</h3>
        <p style="font-size:0.8rem; color:#94a3b8; margin:0;">ELA6105 • Monetary Analytics</p>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# 5. HALAMAN 1: HOME (OVERVIEW & 3D GAUGE)
# ==========================================
def page_home():
    st.markdown("""
    <div class="hero-3d">
        <span class="hero-badge">⚡ 3D Interactive Monetary Dashboard</span>
        <h1 class="hero-title">Analisis Suku Bunga Acuan BI-Rate</h1>
        <p class="hero-subtitle">Eksplorasi kebijakan moneter Bank Indonesia, transmisi suku bunga, inflasi, dan stabilitas nilai tukar dalam antarmuka 3D modern.</p>
    </div>
    """, unsafe_allow_html=True)

    # Metric Cards 3D
    latest = df.iloc[-1]
    prev = df.iloc[-2]
    delta_bi = latest["BI_Rate (%)"] - prev["BI_Rate (%)"]
    delta_label = "Stabil" if delta_bi == 0 else (f"▲ {delta_bi:+.2f}%" if delta_bi > 0 else f"▼ {delta_bi:.2f}%")
    delta_class = "delta-stable" if delta_bi == 0 else ("delta-up" if delta_bi > 0 else "delta-down")

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(f"""
        <div class="card-3d">
            <div class="card-label">BI-Rate Saat Ini</div>
            <div class="card-value">{latest['BI_Rate (%)']:.2f}%</div>
            <span class="card-delta {delta_class}">{delta_label} vs bulan lalu</span>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class="card-3d">
            <div class="card-label">Deposit Facility</div>
            <div class="card-value">{latest['Deposit_Facility (%)']:.2f}%</div>
            <span class="card-delta delta-stable">Batas Bawah Koridor</span>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown(f"""
        <div class="card-3d">
            <div class="card-label">Lending Facility</div>
            <div class="card-value">{latest['Lending_Facility (%)']:.2f}%</div>
            <span class="card-delta delta-up">Batas Atas Koridor</span>
        </div>
        """, unsafe_allow_html=True)
    with c4:
        st.markdown(f"""
        <div class="card-3d">
            <div class="card-label">Inflasi Tahunan (YoY)</div>
            <div class="card-value">{latest['Inflasi_YoY (%)']:.2f}%</div>
            <span class="card-delta delta-down">Target BI: 2.5% ± 1%</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Baris 2: 3D Gauge & Konsep BI-Rate
    col_left, col_right = st.columns([1.2, 1])
    with col_left:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader("🧭 Indikator Kebijakan Moneter (Gauge)")
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=latest["BI_Rate (%)"],
            delta={"reference": df.iloc[-13]["BI_Rate (%)"], "increasing": {"color": "#fb7185"}, "decreasing": {"color": "#00f5a0"}},
            number={"suffix": "%", "font": {"color": "#ffffff", "size": 46}},
            title={"text": "Posisi BI-Rate vs Rata-rata Historis", "font": {"color": "#cbd5e1", "size": 16}},
            gauge={
                "axis": {"range": [2, 8], "tickcolor": "#ffffff"},
                "bar": {"color": "#00f5a0", "thickness": 0.35},
                "bgcolor": "rgba(255,255,255,0.08)",
                "borderwidth": 1,
                "bordercolor": "rgba(255,255,255,0.25)",
                "steps": [
                    {"range": [2, 4], "color": "rgba(56, 189, 248, 0.35)"},
                    {"range": [4, 5.5], "color": "rgba(0, 245, 160, 0.35)"},
                    {"range": [5.5, 8], "color": "rgba(251, 113, 133, 0.35)"}
                ],
                "threshold": {"line": {"color": "#ffffff", "width": 4}, "thickness": 0.75, "value": 5.5}
            }
        ))
        fig_gauge.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font={"color": "#ffffff"},
            height=300,
            margin=dict(l=20, r=20, t=40, b=20)
        )
        st.plotly_chart(fig_gauge, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_right:
        st.markdown("""
        <div class="glass-panel" style="height: 100%;">
            <h3>🏛️ Apa itu BI-Rate?</h3>
            <p style="color:#cbd5e1; line-height:1.7;">
                <b>BI-Rate</b> adalah suku bunga kebijakan yang mencerminkan sikap atau <i>stance</i> kebijakan moneter yang ditetapkan oleh <b>Bank Indonesia</b> dan diumumkan kepada publik setiap Rapat Dewan Gubernur (RDG) bulanan.
            </p>
            <ul style="color:#e2e8f0; line-height:1.8;">
                <li><b>Stabilitas Rupiah:</b> Menarik arus modal asing (capital inflow) saat suku bunga global tinggi.</li>
                <li><b>Pengendalian Inflasi:</b> Menjaga ekspektasi inflasi tetap berada pada sasaran koridor.</li>
                <li><b>Transmisi Perbankan:</b> Memengaruhi suku bunga deposito, KPR, dan kredit investasi.</li>
            </ul>
            <p style="color:#6ee7b7; font-size:0.85rem; margin-top:1rem;">
                💡 <i>Catatan: Dataset pada aplikasi ini adalah data simulasi edukatif untuk keperluan tugas kelompok ELA6105.</i>
            </p>
        </div>
        """, unsafe_allow_html=True)

# ==========================================
# 6. HALAMAN 2: DATA & FILTER INTERAKTIF
# ==========================================
def page_data():
    st.markdown("""
    <div class="hero-3d" style="padding:1.5rem 2rem;">
        <h2 class="hero-title" style="font-size:2rem;">🛢️ Eksplorasi Data BI-Rate</h2>
        <p class="hero-subtitle">Filter, tinjau, dan unduh dataset simulasi kebijakan moneter periode 2022–2026.</p>
    </div>
    """, unsafe_allow_html=True)

    tahun_pilihan = st.multiselect(
        "Filter Berdasarkan Tahun:",
        options=sorted(df["Tahun"].unique()),
        default=sorted(df["Tahun"].unique())
    )
    df_filtered = df[df["Tahun"].isin(tahun_pilihan)].copy()

    col1, col2, col3 = st.columns(3)
    col1.metric("Jumlah Observasi", f"{len(df_filtered)} Bulan")
    col2.metric("BI-Rate Tertinggi", f"{df_filtered['BI_Rate (%)'].max():.2f}%")
    col3.metric("BI-Rate Terendah", f"{df_filtered['BI_Rate (%)'].min():.2f}%")

    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.dataframe(
        df_filtered.style.background_gradient(subset=["BI_Rate (%)", "Inflasi_YoY (%)"], cmap="Teal"),
        use_container_width=True,
        height=400
    )
    st.markdown('</div>', unsafe_allow_html=True)

    csv = df_filtered.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Unduh Data (CSV)",
        data=csv,
        file_name="bi_rate_kelompok_007.csv",
        mime="text/csv"
    )

# ==========================================
# 7. HALAMAN 3: VISUALISASI 3D INTERAKTIF
# ==========================================
def page_visualisasi():
    st.markdown("""
    <div class="hero-3d" style="padding:1.5rem 2rem;">
        <h2 class="hero-title" style="font-size:2rem;">📊 Visualisasi 3D Interaktif</h2>
        <p class="hero-subtitle">Putar, perbesar (zoom), dan arahkan kursor pada grafik 3D untuk menganalisis hubungan BI-Rate, Inflasi, dan Kurs Rupiah.</p>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["🧊 3D Surface Policy Landscape", "🔮 3D Scatter Correlation", "📈 Koridor Suku Bunga"])

    with tab1:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader("3D Surface: Simulasi Dampak BI-Rate & Inflasi terhadap Pertumbuhan Kredit")
        x_bi = np.linspace(3.5, 6.5, 30)
        y_inf = np.linspace(1.5, 6.0, 30)
        X, Y = np.meshgrid(x_bi, y_inf)
        Z = 14.5 - 1.15 * X - 0.35 * Y + 0.4 * np.sin(X * 1.5) * np.cos(Y)

        fig_surface = go.Figure(data=[go.Surface(
            z=Z, x=X, y=Y,
            colorscale="Viridis",
            opacity=0.92,
            contours={"z": {"show": True, "usecolormap": True, "highlightcolor": "#00f5a0", "project_z": True}}
        )])
        fig_surface.update_layout(
            scene=dict(
                xaxis_title="BI-Rate (%)",
                yaxis_title="Inflasi (%)",
                zaxis_title="Growth Kredit (%)",
                xaxis=dict(backgroundcolor="rgba(0,0,0,0)", gridcolor="rgba(255,255,255,0.2)"),
                yaxis=dict(backgroundcolor="rgba(0,0,0,0)", gridcolor="rgba(255,255,255,0.2)"),
                zaxis=dict(backgroundcolor="rgba(0,0,0,0)", gridcolor="rgba(255,255,255,0.2)"),
            ),
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#e2e8f0"),
            height=540,
            margin=dict(l=0, r=0, b=0, t=20)
        )
        st.plotly_chart(fig_surface, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with tab2:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader("3D Scatter Plot: BI-Rate vs Inflasi vs Kurs USD/IDR")
        fig_3d = px.scatter_3d(
            df,
            x="BI_Rate (%)",
            y="Inflasi_YoY (%)",
            z="Kurs_USD_IDR",
            color="Tahun",
            size="Pertumbuhan_Kredit (%)",
            color_continuous_scale="Turbo",
            opacity=0.88,
            hover_data=["Bulan"]
        )
        fig_3d.update_layout(
            scene=dict(
                xaxis_title="BI-Rate (%)",
                yaxis_title="Inflasi YoY (%)",
                zaxis_title="Kurs USD/IDR",
                xaxis=dict(gridcolor="rgba(255,255,255,0.2)"),
                yaxis=dict(gridcolor="rgba(255,255,255,0.2)"),
                zaxis=dict(gridcolor="rgba(255,255,255,0.2)"),
            ),
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#e2e8f0"),
            height=540,
            margin=dict(l=0, r=0, b=0, t=20)
        )
        st.plotly_chart(fig_3d, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with tab3:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader("Tren Koridor Suku Bunga Bank Indonesia (2022–2026)")
        fig_line = go.Figure()
        fig_line.add_trace(go.Scatter(
            x=df["Bulan"], y=df["Lending_Facility (%)"],
            mode="lines", name="Lending Facility",
            line=dict(color="#fb7185", dash="dash", width=2)
        ))
        fig_line.add_trace(go.Scatter(
            x=df["Bulan"], y=df["BI_Rate (%)"],
            mode="lines+markers", name="BI-Rate",
            line=dict(color="#00f5a0", width=3.5),
            marker=dict(size=5, color="#00d9f5")
        ))
        fig_line.add_trace(go.Scatter(
            x=df["Bulan"], y=df["Deposit_Facility (%)"],
            mode="lines", name="Deposit Facility",
            line=dict(color="#38bdf8", dash="dash", width=2),
            fill="tonexty", fillcolor="rgba(0, 245, 160, 0.08)"
        ))
        fig_line.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(255,255,255,0.03)",
            font=dict(color="#e2e8f0"),
            xaxis=dict(gridcolor="rgba(255,255,255,0.1)"),
            yaxis=dict(title="Persentase (%)", gridcolor="rgba(255,255,255,0.1)"),
            hovermode="x unified",
            height=450
        )
        st.plotly_chart(fig_line, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

# ==========================================
# 8. HALAMAN 4: PROFIL KELOMPOK 007
# ==========================================
def page_profil():
    st.markdown("""
    <div class="hero-3d" style="padding:1.5rem 2rem;">
        <h2 class="hero-title" style="font-size:2rem;">👤 Profil Kelompok 007</h2>
        <p class="hero-subtitle">Mata Kuliah ELA6105 • Universitas Trisakti</p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    members = [
        ("Ketua Kelompok", "Anggota 1", "NIM: 064002xxxxxx", "Data Engineering & UI 3D"),
        ("Anggota", "Anggota 2", "NIM: 064002xxxxxx", "Analisis Kebijakan BI-Rate"),
        ("Anggota", "Anggota 3", "NIM: 064002xxxxxx", "Visualisasi 3D & Storytelling"),
    ]
    for col, (role, name, nim, job) in zip([c1, c2, c3], members):
        with col:
            st.markdown(f"""
            <div class="card-3d" style="text-align:center;">
                <div style="font-size:2.5rem; margin-bottom:0.5rem;">🧑‍💻</div>
                <div class="card-label">{role}</div>
                <h3 style="margin:0.4rem 0; color:#ffffff;">{name}</h3>
                <p style="color:#00f5a0; font-weight:600; margin:0;">{nim}</p>
                <p style="color:#cbd5e1; font-size:0.9rem; margin-top:0.5rem;">{job}</p>
            </div>
            """, unsafe_allow_html=True)

# ==========================================
# 9. SISTEM NAVIGASI (SESUAI TEMPLATE ASLI)
# ==========================================
pages = [
    st.Page(page_home, title="Home", icon="📋", default=True),
    st.Page(page_data, title="Data", icon="🛢️"),
    st.Page(page_visualisasi, title="Visualisasi 3D", icon="📊"),
    st.Page(page_profil, title="Profil", icon="👤")
]

pg = st.navigation(
    pages,
    position="sidebar",
    expanded=True
)

pg.run()