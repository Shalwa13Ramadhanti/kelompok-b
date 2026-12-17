#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:29
# Distributed under terms of the MIT license.

"""
Source code lengkap tugas kelompok ELA6105
Kelompok B - Dashboard Analisis BI Rate Indonesia
"""

import streamlit as st
import pandas as pd
import numpy as np

# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================
st.set_page_config(
    page_title="Kelompok B - Analisis BI Rate",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# 2. GLOBAL CUSTOM CSS (PASTEL PALETTE)
# ==========================================
st.markdown("""
    <style>
    /* Background utama & teks */
    .stApp {
        background-color: #FFFFFF;
        color: #2D3748;
    }

    /* Background Sidebar */
    [data-testid="stSidebar"] {
        background-color: #F4F5FA;
        border-right: 1px solid #E5E9F2;
    }

    /* Kotak Control Panel di Sidebar */
    .sidebar-panel {
        background: linear-gradient(135deg, #ECE8F8 0%, #F4F5FA 100%);
        border: 1px solid #E2DEF0;
        border-radius: 14px;
        padding: 14px 16px;
        margin-top: 12px;
        margin-bottom: 14px;
    }
    .sidebar-panel-label {
        font-size: 0.70rem;
        font-weight: 700;
        letter-spacing: 0.05em;
        color: #6B7280;
        text-transform: uppercase;
        margin-bottom: 4px;
    }
    .sidebar-panel-title {
        font-size: 0.98rem;
        font-weight: 700;
        color: #2D3748;
        margin-bottom: 2px;
    }
    .sidebar-panel-desc {
        font-size: 0.80rem;
        color: #64748B;
        margin: 0;
    }

    /* Hero Banner Gradient (Lavender ke Mint) */
    .hero-card {
        background: linear-gradient(120deg, #E8E2F4 0%, #EDF2F8 50%, #E1F2EA 100%);
        border-radius: 20px;
        padding: 30px 34px;
        margin-bottom: 24px;
        border: 1px solid #E6EBF2;
    }
    .hero-badge {
        display: inline-block;
        background-color: rgba(255, 255, 255, 0.85);
        color: #4B5563;
        font-size: 0.74rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        padding: 5px 14px;
        border-radius: 999px;
        margin-bottom: 12px;
        text-transform: uppercase;
    }
    .hero-title {
        font-size: 2rem;
        font-weight: 800;
        color: #2D3748;
        margin: 0 0 10px 0;
        line-height: 1.2;
    }
    .hero-desc {
        font-size: 0.98rem;
        color: #4A5568;
        margin: 0;
        line-height: 1.55;
        max-width: 860px;
    }

    /* Metric Cards Pastel */
    .pastel-card {
        border-radius: 16px;
        padding: 20px 22px;
        height: 100%;
        border: 1px solid rgba(255, 255, 255, 0.7);
        box-shadow: 0 2px 8px rgba(45, 55, 72, 0.03);
    }
    .card-blue   { background-color: #DCE8F7; }
    .card-purple { background-color: #EAE0F5; }
    .card-green  { background-color: #DDF2E8; }
    .card-peach  { background-color: #F9E6DC; }

    .card-label {
        font-size: 0.74rem;
        font-weight: 700;
        letter-spacing: 0.04em;
        color: #4A5568;
        text-transform: uppercase;
        margin-bottom: 8px;
    }
    .card-value {
        font-size: 1.65rem;
        font-weight: 800;
        color: #1A202C;
        margin: 0 0 6px 0;
    }
    .card-sub {
        font-size: 0.80rem;
        color: #5A6577;
        margin: 0;
    }

    /* Pill Tags */
    .pill-container {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        margin-top: 18px;
        margin-bottom: 18px;
    }
    .pill-tag {
        background-color: #EEF1F7;
        color: #374151;
        font-size: 0.80rem;
        font-weight: 600;
        padding: 6px 14px;
        border-radius: 999px;
        border: 1px solid #E2E8F0;
    }

    /* Profile Card */
    .profile-card {
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 16px;
        padding: 20px;
        margin-bottom: 14px;
    }
    .profile-name {
        font-size: 1.05rem;
        font-weight: 700;
        color: #1E293B;
        margin: 0 0 4px 0;
    }
    .profile-role {
        font-size: 0.84rem;
        color: #64748B;
        margin: 0;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 3. DATA SIMULASI (Ganti dengan pd.read_csv() dataset asli Anda)
# ==========================================
@st.cache_data
def load_data():
    dates = pd.date_range(start="2020-01-01", end="2026-12-01", freq="MS")
    np.random.seed(42)
    bi_rate = np.round(np.clip(5.25 + np.cumsum(np.random.choice([-0.25, 0, 0.25], size=len(dates))), 3.50, 6.25), 2)
    inflasi = np.round(np.clip(3.0 + np.random.normal(0, 0.8, size=len(dates)), 1.3, 5.9), 2)
    df = pd.DataFrame({
        "Tanggal": dates,
        "Tahun": dates.year,
        "BI_Rate (%)": bi_rate,
        "Inflasi_YoY (%)": inflasi,
        "Spread_SukuBunga": np.round(bi_rate - inflasi, 2)
    })
    return df

df = load_data()

# ==========================================
# 4. DEFINISI 4 HALAMAN DALAM 1 FILE
# ==========================================

def page_home():
    with st.sidebar:
        st.markdown("""
            <div class="sidebar-panel">
                <div class="sidebar-panel-label">PANEL KONTROL • PAGE 1</div>
                <div class="sidebar-panel-title">📋 Ringkasan Proyek</div>
                <p class="sidebar-panel-desc">Navigasi cepat dashboard analisis BI Rate Kelompok B.</p>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("""
        <div class="hero-card">
            <div class="hero-badge">PAGE 1 • BERANDA</div>
            <h1 class="hero-title">Dashboard Analisis BI Rate Indonesia</h1>
            <p class="hero-desc">
                Eksplorasi interaktif perkembangan suku bunga acuan <b>Bank Indonesia (BI Rate)</b> serta 
                kaitannya dengan indikator inflasi dan kebijakan moneter nasional. Proyek ini disusun untuk 
                memenuhi tugas kelompok mata kuliah <b>ELA6105</b>.
            </p>
        </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("""
            <div class="pastel-card card-blue">
                <div class="card-label">🏦 FOKUS UTAMA</div>
                <div class="card-value">BI Rate</div>
                <p class="card-sub">Suku bunga acuan Bank Indonesia</p>
            </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
            <div class="pastel-card card-purple">
                <div class="card-label">🗂️ TOTAL OBSERVASI</div>
                <div class="card-value">{len(df)} Bulan</div>
                <p class="card-sub">Periode 2020 – 2026</p>
            </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
            <div class="pastel-card card-green">
                <div class="card-label">📊 FITUR UTAMA</div>
                <div class="card-value">4 Halaman</div>
                <p class="card-sub">Home, Data, Visualisasi & Profil</p>
            </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown("""
            <div class="pastel-card card-peach">
                <div class="card-label">👥 PENYUSUN</div>
                <div class="card-value">Kelompok B</div>
                <p class="card-sub">Mata Kuliah ELA6105</p>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("""
        <div class="pill-container">
            <span class="pill-tag">BI-Rate • Kebijakan Moneter</span>
            <span class="pill-tag">Inflasi YoY</span>
            <span class="pill-tag">Eksplorasi Data Interaktif</span>
            <span class="pill-tag">Visualisasi Tren Historis</span>
        </div>
    """, unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["📌 Panduan Navigasi", "ℹ️ Tentang Aplikasi"])
    with tab1:
        st.markdown("""
        * **Home:** Ringkasan proyek, tujuan analisis, dan gambaran umum dashboard.
        * **Data:** Eksplorasi tabel dataset, filter tahun, statistik deskriptif, dan kamus data.
        * **Visualisasi:** Grafik tren pergerakan BI Rate dan perbandingan dengan inflasi.
        * **Profil:** Informasi anggota Kelompok B dan pembagian tugas proyek.
        """)
    with tab2:
        st.write(
            "Aplikasi ini dibangun menggunakan **Python** dan **Streamlit** dengan konsep desain bersih "
            "berbasis palet warna pastel agar metrik makroekonomi mudah dibaca dan dieksplorasi."
        )


def page_data():
    with st.sidebar:
        st.markdown("""
            <div class="sidebar-panel">
                <div class="sidebar-panel-label">PANEL KONTROL • PAGE 2</div>
                <div class="sidebar-panel-title">🛢️ Filter Data BI Rate</div>
                <p class="sidebar-panel-desc">Atur rentang tahun yang ingin dieksplorasi.</p>
            </div>
        """, unsafe_allow_html=True)
        semua_tahun = sorted(df["Tahun"].unique().tolist())
        pilih_tahun = st.multiselect("Pilih Tahun", semua_tahun, default=semua_tahun)

    df_filtered = df[df["Tahun"].isin(pilih_tahun)] if pilih_tahun else df

    st.markdown("""
        <div class="hero-card">
            <div class="hero-badge">PAGE 2 • EKSPLORASI DATA</div>
            <h1 class="hero-title">Dataset BI Rate & Inflasi</h1>
            <p class="hero-desc">
                Eksplorasi data historis bulanan suku bunga acuan Bank Indonesia (BI Rate), tingkat inflasi 
                tahunan (YoY), serta selisih (spread) riil kebijakan moneter.
            </p>
        </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""
            <div class="pastel-card card-blue">
                <div class="card-label">📄 TOTAL BARIS</div>
                <div class="card-value">{len(df_filtered):,}</div>
                <p class="card-sub">Dari {len(df):,} baris penuh</p>
            </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
            <div class="pastel-card card-purple">
                <div class="card-label">📈 RATA-RATA BI RATE</div>
                <div class="card-value">{df_filtered['BI_Rate (%)'].mean():.2f}%</div>
                <p class="card-sub">Nilai rata-rata periode terpilih</p>
            </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
            <div class="pastel-card card-green">
                <div class="card-label">📅 TAHUN AKTIF</div>
                <div class="card-value">{len(pilih_tahun)} / {len(semua_tahun)}</div>
                <p class="card-sub">Rentang 2020 – 2026</p>
            </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown(f"""
            <div class="pastel-card card-peach">
                <div class="card-label">⚡ RATA-RATA SPREAD</div>
                <div class="card-value">{df_filtered['Spread_SukuBunga'].mean():.2f}%</div>
                <p class="card-sub">Selisih BI Rate dan Inflasi</p>
            </div>
        """, unsafe_allow_html=True)

    st.write("")
    tab_tbl, tab_stat, tab_kamus = st.tabs(["📊 Tabel Data Interaktif", "📉 Statistik Deskriptif", "ℹ️ Kamus Dataset"])
    with tab_tbl:
        st.dataframe(df_filtered, use_container_width=True, hide_index=True)
    with tab_stat:
        st.dataframe(df_filtered[["BI_Rate (%)", "Inflasi_YoY (%)", "Spread_SukuBunga"]].describe().T, use_container_width=True)
    with tab_kamus:
        st.markdown("""
        * **Tanggal:** Bulan dan tahun pencatatan data.
        * **BI_Rate (%):** Suku bunga acuan Bank Indonesia (persentase).
        * **Inflasi_YoY (%):** Tingkat inflasi tahunan Indonesia (Year-on-Year).
        * **Spread_SukuBunga:** Selisih antara BI Rate dan Inflasi (indikator suku bunga riil sederhana).
        """)


def page_visualisasi():
    with st.sidebar:
        st.markdown("""
            <div class="sidebar-panel">
                <div class="sidebar-panel-label">PANEL KONTROL • PAGE 3</div>
                <div class="sidebar-panel-title">📊 Pengaturan Grafik</div>
                <p class="sidebar-panel-desc">Pilih indikator yang ingin ditampilkan pada grafik.</p>
            </div>
        """, unsafe_allow_html=True)
        indikator = st.multiselect(
            "Indikator Grafik",
            ["BI_Rate (%)", "Inflasi_YoY (%)", "Spread_SukuBunga"],
            default=["BI_Rate (%)", "Inflasi_YoY (%)"]
        )

    st.markdown("""
        <div class="hero-card">
            <div class="hero-badge">PAGE 3 • VISUALISASI</div>
            <h1 class="hero-title">Visualisasi Tren & Perbandingan</h1>
            <p class="hero-desc">
                Analisis visual pergerakan BI Rate terhadap dinamika inflasi untuk melihat arah kebijakan 
                moneter sepanjang periode pengamatan.
            </p>
        </div>
    """, unsafe_allow_html=True)

    if indikator:
        st.subheader("Tren Pergerakan Indikator dari Waktu ke Waktu")
        chart_df = df.set_index("Tanggal")[indikator]
        st.line_chart(chart_df, height=380)

        st.subheader("Rata-rata Tahunan")
        yearly_df = df.groupby("Tahun")[indikator].mean()
        st.bar_chart(yearly_df, height=320)
    else:
        st.warning("Silakan pilih minimal satu indikator di panel kontrol sebelah kiri.")


def page_profil():
    with st.sidebar:
        st.markdown("""
            <div class="sidebar-panel">
                <div class="sidebar-panel-label">PANEL KONTROL • PAGE 4</div>
                <div class="sidebar-panel-title">👤 Profil Tim</div>
                <p class="sidebar-panel-desc">Daftar anggota Kelompok B - ELA6105.</p>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("""
        <div class="hero-card">
            <div class="hero-badge">PAGE 4 • PROFIL KELOMPOK</div>
            <h1 class="hero-title">Anggota Kelompok B</h1>
            <p class="hero-desc">
                Tim penyusun Dashboard Analisis BI Rate untuk mata kuliah <b>ELA6105</b>, 
                Program Studi Ekonomi Pembangunan, Universitas Trisakti.
            </p>
        </div>
    """, unsafe_allow_html=True)

    anggota = [
        ("Cheryll Zahra Sofiarossa", "Koordinator & Analisis Data", "NIM: 021002401012"),
        ("Putri Shalwa Ramadhanti", "Pengolahan Dataset & Python", "NIM: 021002401006"),
        ("Nayla Syawal Leva Mbolik", "Visualisasi & Desain UI", "NIM: 021002401005"),
        ("Arum Salsabila Putri", "Dokumentasi & Laporan", "NIM: 021002405004"),
    ]

    col1, col2 = st.columns(2)
    for i, (nama, peran, nim) in enumerate(anggota):
        with (col1 if i % 2 == 0 else col2):
            st.markdown(f"""
                <div class="profile-card">
                    <div class="profile-name">👤 {nama}</div>
                    <p class="profile-role">{peran} • {nim}</p>
                </div>
            """, unsafe_allow_html=True)


# ==========================================
# 5. NAVIGASI MULTIPAGE
# ==========================================
pages = [
    st.Page(page_home, title="Home", icon="📋"),
    st.Page(page_data, title="Data", icon="🛢️"),
    st.Page(page_visualisasi, title="Visualisasi", icon="📊"),
    st.Page(page_profil, title="Profil", icon="👤"),
]

pg = st.navigation(
    pages,
    position="sidebar",
    expanded=True
)

pg.run()