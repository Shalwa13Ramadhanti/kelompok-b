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
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;800&display=swap');

/* Global Font & Fresh Aurora Background */
html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
    color: #f8fafc;
}

.stApp {
    background: linear-gradient(135deg, #0b132b 0%, #0f2027 35%, #114b5f 70%, #028090 100%);
    background-attachment: fixed;
    color: #f8fafc;
}

/* Sidebar Glassmorphism */
[data-testid="stSidebar"] {
    background: rgba(11, 19, 43, 0.78) !important;
    backdrop-filter: blur(18px) !important;
    -webkit-backdrop-filter: blur(18px) !important;
    border-right: 1px solid rgba(56, 239, 125, 0.25);
    box-shadow: 6px 0 30px rgba(0, 0, 0, 0.45);
}

[data-testid="stSidebar"] * {
    color: #f1f5f9 !important;
}

/* Hero Banner */
.hero-box {
    background: linear-gradient(135deg, rgba(17, 153, 142, 0.28) 0%, rgba(56, 239, 125, 0.14) 50%, rgba(0, 210, 255, 0.22) 100%);
    border: 1px solid rgba(255, 255, 255, 0.24);
    border-radius: 24px;
    padding: 2.2rem 2.5rem;
    margin-bottom: 1.8rem;
    backdrop-filter: blur(16px);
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
}

.hero-badge {
    display: inline-block;
    padding: 6px 14px;
    border-radius: 50px;
    background: linear-gradient(90deg, #00f5a0, #00d9f5);
    color: #06283d !important;
    -webkit-text-fill-color: #06283d !important;
    font-weight: 800;
    font-size: 0.78rem;
    letter-spacing: 1.2px;
    text-transform: uppercase;
    margin-bottom: 0.8rem;
    box-shadow: 0 4px 15px rgba(0, 245, 160, 0.4);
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
    color: #e2e8f0;
    font-size: 1.05rem;
    margin-top: 0.6rem;
    margin-bottom: 0;
}

/* Metric Cards */
.metric-card {
    background: linear-gradient(145deg, rgba(255, 255, 255, 0.13), rgba(255, 255, 255, 0.05));
    border: 1px solid rgba(255, 255, 255, 0.2);
    border-radius: 20px;
    padding: 1.4rem 1.5rem;
    backdrop-filter: blur(12px);
    box-shadow:
        0 12px 24px rgba(0, 0, 0, 0.3),
        inset 0 1px 1px rgba(255, 255, 255, 0.3);
    transition: all 0.3s ease;
    height: 100%;
}

.metric-card:hover {
    transform: translateY(-6px) scale(1.015);
    border-color: rgba(0, 245, 160, 0.6);
    box-shadow:
        0 22px 35px rgba(0, 0, 0, 0.45),
        0 0 22px rgba(0, 245, 160, 0.25);
}

.card-label {
    font-size: 0.82rem;
    font-weight: 700;
    color: #cbd5e1;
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

.delta-up { background: rgba(251, 113, 133, 0.22); color: #fecdd3; }
.delta-stable { background: rgba(56, 239, 125, 0.22); color: #a7f3d0; }
.delta-down { background: rgba(56, 189, 248, 0.22); color: #bae6fd; }

/* Sidebar Badge Box */
.brand-badge-box {
    margin: 12px auto 16px auto;
    padding: 16px 14px;
    border-radius: 18px;
    background: linear-gradient(135deg, rgba(0, 245, 160, 0.18), rgba(0, 217, 245, 0.18));
    border: 1px solid rgba(255, 255, 255, 0.3);
    text-align: center;
    box-shadow: 0 10px 25px rgba(0, 0, 0, 0.3);
}

/* Info / Glass Panel */
.glass-panel {
    background: rgba(255, 255, 255, 0.07);
    border: 1px solid rgba(255, 255, 255, 0.16);
    border-radius: 20px;
    padding: 1.5rem;
    backdrop-filter: blur(12px);
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.25);
    margin-bottom: 1.2rem;
    color: #f8fafc;
}

/* Paksa semua label, radio, selectbox, multiselect, dan number input berwarna terang */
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

/* Hide default Streamlit footer */
footer { visibility: hidden; }
.stDataFrame { border-radius: 15px; overflow: hidden; }
</style>
""", unsafe_allow_html=True)