#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# Modified for 3D BI Exchange Rate & Monetary Context - Kelompok 007
# Distributed under terms of the MIT license.

"""
Aplikasi Streamlit 3D Interaktif - Analisis Kurs BI (bi.csv) & Kebijakan Moneter (ELA6105)
Kelompok 007
"""

import os
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px

# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================
st.set_page_config(
    page_title="BI Exchange 3D Analytics | Kelompok 007",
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

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    .stApp {
        background: linear-gradient(135deg, #0b132b 0%, #0f2027 35%, #114b5f 70%, #028090 100%);
        background-attachment: fixed;
        color: #f0f9ff;
    }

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

    .card-3d {
        background: linear-gradient(145deg, rgba(255, 255, 255, 0.12), rgba(255, 255, 255, 0.04));
        border: 1px solid rgba(255, 255, 255, 0.18);
        border-radius: 20px;
        padding: 1.4rem 1.5rem;
        backdrop

