
#! /usr/bin/env python3
# -*- coding: utf-8 -*-

from pathlib import Path
import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

# ==============================================================================
# KONFIGURASI HALAMAN
# ==============================================================================
try:
    st.set_page_config(
        page_title="Eksplorasi Data | Kurs BI (IDR)",
        page_icon="💱",
        layout="wide",
        initial_sidebar_state="expanded",
    )
except Exception:
    pass

alt.data_transformers.disable_max_rows()

# ==============================================================================
# KAMUS MATA UANG
# ==============================================================================
CURRENCY_NAMES = {
    "AUD": "Dolar Australia",
    "BND": "Dolar Brunei",
    "CAD": "Dolar Kanada",
    "CHF": "Franc Swiss",
    "CNH": "Yuan Tiongkok (Offshore)",
    "CNY": "Yuan Tiongkok (Onshore)",
    "DKK": "Krone Denmark",
    "EUR": "Euro",
    "GBP": "Poundsterling Inggris",
    "HKD": "Dolar Hong Kong",
    "JPY": "Yen Jepang",
    "KRW": "Won Korea Selatan",
    "KWD": "Dinar Kuwait",
    "LAK": "Kip Laos",
    "MYR": "Ringgit Malaysia",
    "NOK": "Krone Norwegia",
    "NZD": "Dolar Selandia Baru",
    "PGK": "Kina Papua Nugini",
    "PHP": "Peso Filipina",
    "SAR": "Riyal Arab Saudi",
    "SEK": "Krona Swedia",
    "SGD": "Dolar Singapura",
    "THB": "Baht Thailand",
    "USD": "Dolar Amerika Serikat",
    "VND": "Dong Vietnam",
}

PASTEL_PALETTE = [
    "#829FC5", "#C7B5DF", "#91C7B3", "#F2BFA7", "#E8C979",
    "#A9BCE0", "#D9A9C5", "#9BC9D1", "#B5C7A8", "#B5A4D4",
    "#E5B9A5", "#8FAFC4", "#D5C2A8", "#A7C5C0", "#C5AEDB",
    "#E7C5D1", "#A9B6D2", "#B7D5C2", "#F0D2A7", "#9FB8D5",
    "#D2B4C8", "#A5C7D8", "#C4C5A1", "#E6B6A9", "#B5B8D8",
]

# ==============================================================================
# FUNGSI HTML
# ==============================================================================
def render_html(html: str) -> None:
    cleaned = "\n".join(
        line.strip() for line in html.splitlines() if line.strip()
    )
    st.markdown(cleaned, unsafe_allow_html=True)


# ==============================================================================
# CUSTOM CSS - 3D PASTEL FINTECH DESIGN
# ==============================================================================
render_html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --navy: #34445F;
    --blue: #829FC5;
    --purple: #B5A4D4;
    --mint: #91C7B3;
    --peach: #F2BFA7;
    --cream: #F8F7F4;
    --text: #3F4B60;
    --muted: #8290A5;
}

/* Background */
.stApp {
    background:
        radial-gradient(circle at 5% 5%, rgba(199,181,223,.20), transparent 28%),
        radial-gradient(circle at 95% 10%, rgba(145,199,179,.18), transparent 25%),
        linear-gradient(135deg, #F7F8FC 0%, #F4F5FA 48%, #F9F6F4 100%);
    font-family: 'Plus Jakarta Sans', sans-serif;
}

/* Main spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

/* General text */
h1, h2, h3, h4, p, label {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    color: var(--text);
}

/* Hero banner */
.hero-banner {
    position: relative;
    overflow: hidden;
    background: linear-gradient(120deg, #DCE5F2 0%, #E7DFF1 48%, #DCEFE8 100%);
    padding: 2.1rem 2.3rem;
    border-radius: 25px;
    color: #34445F;
    box-shadow:
        0 15px 35px rgba(103, 124, 157, .13),
        inset 0 1px 0 rgba(255,255,255,.85);
    margin-bottom: 1.5rem;
    border: 1px solid rgba(255,255,255,.8);
}

.hero-banner::before {
    content: "";
    position: absolute;
    width: 230px;
    height: 230px;
    right: 5%;
    top: -100px;
    border-radius: 50%;
    background: rgba(255,255,255,.30);
    box-shadow: 0 0 0 25px rgba(255,255,255,.10),
                0 0 0 50px rgba(255,255,255,.07);
}

.hero-banner::after {
    content: "💱";
    position: absolute;
    right: 8%;
    bottom: 12%;
    font-size: 4.5rem;
    opacity: .30;
    transform: rotate(-12deg);
}

.hero-badge {
    display: inline-block;
    background: rgba(255,255,255,.58);
    color: #627895;
    font-size: .72rem;
    font-weight: 800;
    letter-spacing: .08em;
    text-transform: uppercase;
    padding: .42rem .9rem;
    border-radius: 999px;
    margin-bottom: .8rem;
    border: 1px solid rgba(255,255,255,.8);
}

.hero-title {
    font-size: 2rem;
    font-weight: 800;
    margin: 0 0 .55rem 0;
    line-height: 1.25;
    color: #35465F;
    position: relative;
    z-index: 1;
}

.hero-subtitle {
    font-size: .94rem;
    margin: 0;
    color: #63748B;
    line-height: 1.7;
    max-width: 850px;
    position: relative;
    z-index: 1;
}

/* KPI Cards */
.kpi-card {
    border-radius: 20px;
    padding: 1.25rem 1.3rem;
    color: #3E4D63;
    min-height: 135px;
    box-shadow:
        0 12px 25px rgba(77, 94, 123, .10),
        inset 0 1px 0 rgba(255,255,255,.85);
    margin-bottom: .8rem;
    border: 1px solid rgba(255,255,255,.8);
    transition: all .25s ease;
}

.kpi-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 18px 32px rgba(77,94,123,.17);
}

.kpi-blue {
    background: linear-gradient(135deg, #DCE8F7, #C8D8EC);
}

.kpi-purple {
    background: linear-gradient(135deg, #E8DFF2, #D8C9E9);
}

.kpi-green {
    background: linear-gradient(135deg, #DCEFE7, #C4E2D6);
}

.kpi-orange {
    background: linear-gradient(135deg, #F7E5D9, #F1D3C2);
}

.kpi-label {
    font-size: .73rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: .06em;
    color: #63748B;
    margin-bottom: .45rem;
}

.kpi-value {
    font-size: 1.65rem;
    font-weight: 800;
    line-height: 1.25;
    margin: 0;
    color: #34445F;
}

.kpi-note {
    font-size: .75rem;
    color: #708097;
    margin-top: .4rem;
}

/* Section title */
.section-pill {
    display: inline-block;
    background: linear-gradient(90deg, #E8EDF6, #F0EAF5);
    color: #485B76;
    border-left: 5px solid #A5B8D2;
    padding: .55rem 1rem;
    border-radius: 11px;
    font-weight: 800;
    font-size: .94rem;
    margin: .65rem 0 1rem 0;
    box-shadow: 0 4px 12px rgba(100,120,150,.07);
}

/* Currency chips */
.chip-row {
    display: flex;
    flex-wrap: wrap;
    gap: .5rem;
    margin: .5rem 0 1.2rem 0;
}

.currency-chip {
    background: linear-gradient(135deg, #EDF1F8, #F1ECF6);
    color: #63748B;
    border: 1px solid #DCE3EF;
    padding: .35rem .8rem;
    border-radius: 999px;
    font-size: .75rem;
    font-weight: 700;
}

/* Dictionary cards */
.dict-card {
    border-radius: 17px;
    padding: 1.1rem 1.2rem;
    color: #43536B;
    margin-bottom: .9rem;
    min-height: 112px;
    box-shadow:
        0 8px 18px rgba(77,94,123,.09),
        inset 0 1px 0 rgba(255,255,255,.8);
    border: 1px solid rgba(255,255,255,.8);
    transition: transform .2s ease;
}

.dict-card:hover {
    transform: translateY(-3px);
}

.dict-title {
    font-family: monospace;
    font-size: 1.05rem;
    font-weight: 800;
    margin-bottom: .35rem;
    color: #43536B;
}

.dict-desc {
    font-size: .83rem;
    line-height: 1.55;
    margin: 0;
    color: #63748B;
}

/* Quality badges */
.quality-badge {
    border-radius: 17px;
    padding: 1rem .8rem;
    text-align: center;
    color: #43536B !important;
    font-weight: 800;
    margin-bottom: .7rem;
    min-height: 105px;
    box-shadow: 0 8px 18px rgba(77,94,123,.09);
    border: 1px solid rgba(255,255,255,.8);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #F0F2F8 0%, #F5F0F7 100%);
    border-right: 1px solid #E3E6EF;
}

.sidebar-header {
    background: linear-gradient(135deg, #DCE5F2, #E8DFF1);
    padding: 1.1rem;
    border-radius: 17px;
    color: #43536B;
    margin-bottom: 1rem;
    box-shadow: 0 8px 18px rgba(77,94,123,.09);
    border: 1px solid rgba(255,255,255,.8);
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: rgba(255,255,255,.55);
    padding: 8px;
    border-radius: 15px;
    border: 1px solid #E7E9F0;
}

.stTabs [data-baseweb="tab"] {
    border-radius: 10px;
    padding: 10px 15px;
    color: #74839A;
    font-weight: 700;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #DCE5F2, #E8DFF1) !important;
    color: #43536B !important;
}

/* Inputs */
.stMultiSelect, .stSelectbox, .stDateInput, .stRadio, .stTextInput {
    border-radius: 12px;
}

div[data-baseweb="select"] > div {
    background-color: rgba(255,255,255,.75);
    border-color: #DDE3ED;
    border-radius: 11px;
}

.stButton > button,
.stDownloadButton > button {
    border-radius: 12px;
    border: 1px solid #D6DFEC;
    background: linear-gradient(135deg, #DCE5F2, #E8DFF1);
    color: #43536B;
    font-weight: 800;
    box-shadow: 0 5px 12px rgba(77,94,123,.08);
    transition: all .2s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    transform: translateY(-2px);
    border-color: #B9C9DE;
    color: #34445F;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border: 1px solid #E3E7EF;
    border-radius: 13px;
    overflow: hidden;
    box-shadow: 0 5px 14px rgba(77,94,123,.05);
}

/* Expanders */
[data-testid="stExpander"] {
    border: 1px solid #E3E7EF;
    border-radius: 13px;
    background: rgba(255,255,255,.45);
}

/* Footer */
.footer-note {
    text-align: center;
    font-size: .8rem;
    color: #8995A8;
    padding: 1.5rem 0 .5rem 0;
    border-top: 1px solid #E6E8EF;
    margin-top: 2rem;
}

/* Remove excessive top decoration */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

</style>
""")

# ==============================================================================
# FUNGSI BANTU DATA
# ==============================================================================
def find_data_file(filename="bi.csv"):
    script_file = globals().get("__file__")
    candidates = [Path(filename)]

    if script_file:
        script_dir = Path(script_file).resolve().parent
        candidates.extend([
            script_dir / filename,
            script_dir.parent / filename
        ])

    for path in candidates:
        if path.exists():
            return path

    return None


@st.cache_data(show_spinner="Memuat dan menyiapkan data Kurs BI...")
def load_raw_data(source):
    df = pd.read_csv(source)

    required = {"date", "base", "quote", "type", "value"}
    missing = required.difference(df.columns)

    if missing:
        raise ValueError(
            f"Kolom berikut tidak ditemukan dalam CSV: {', '.join(sorted(missing))}"
        )

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["base"] = df["base"].astype(str).str.strip().str.upper()
    df["quote"] = df["quote"].astype(str).str.strip().str.upper()
    df["type"] = df["type"].astype(str).str.strip().str.lower()
    df["value"] = pd.to_numeric(df["value"], errors="coerce")

    df = df.dropna(subset=["date", "base", "quote", "type"])

    return df.sort_values(
        ["date", "base", "type"]
    ).reset_index(drop=True)


@st.cache_data(show_spinner=False)
def build_pivot_data(df):
    pivot = (
        df.pivot_table(
            index=["date", "base", "quote"],
            columns="type",
            values="value",
            aggfunc="first",
        )
        .reset_index()
        .rename_axis(None, axis=1)
    )

    if "buy" not in pivot.columns:
        pivot["buy"] = np.nan

    if "sell" not in pivot.columns:
        pivot["sell"] = np.nan

    pivot["mid"] = (pivot["buy"] + pivot["sell"]) / 2
    pivot["spread"] = pivot["sell"] - pivot["buy"]

    pivot["spread_pct"] = np.where(
        pivot["mid"] > 0,
        (pivot["spread"] / pivot["mid"]) * 100,
        np.nan,
    )

    pivot["currency_name"] = (
        pivot["base"].map(CURRENCY_NAMES).fillna(pivot["base"])
    )

    return pivot.sort_values(
        ["date", "base"]
    ).reset_index(drop=True)


def format_idr(value):
    if pd.isna(value):
        return "-"

    formatted = f"{value:,.4f}" if abs(value) < 10 else f"{value:,.2f}"

    return "Rp " + formatted.replace(",", "X").replace(".", ",").replace("X", ".")


def safe_max_spread(series):
    if series.empty:
        return 2.0

    val = series.max()

    return float(val) if pd.notna(val) and val > 0 else 2.0


def aggregate_for_chart(pivot_df, resolution):
    d = pivot_df.copy()
    num_cols = ["buy", "sell", "mid", "spread", "spread_pct"]

    if resolution == "Mingguan":
        d["date"] = d["date"].dt.to_period("W").dt.start_time
        return d.groupby(
            ["date", "base", "currency_name"], as_index=False
        )[num_cols].mean()

    if resolution == "Bulanan":
        d["date"] = d["date"].dt.to_period("M").dt.to_timestamp()
        return d.groupby(
            ["date", "base", "currency_name"], as_index=False
        )[num_cols].mean()

    return d[["date", "base", "currency_name"] + num_cols].copy()


# ==============================================================================
# PEMUATAN DATA CSV
# ==============================================================================
csv_path = find_data_file("bi.csv")

if csv_path is not None:
    raw_df = load_raw_data(str(csv_path))
else:
    st.warning(
        "File bi.csv belum ditemukan otomatis. Silakan unggah file CSV di bawah ini."
    )

    uploaded = st.file_uploader(
        "Unggah dataset bi.csv",
        type=["csv"],
    )

    if uploaded is None:
        st.info(
            "Letakkan bi.csv sejajar dengan app.py atau di dalam folder pages/."
        )
        st.stop()

    raw_df = load_raw_data(uploaded)

if raw_df.empty:
    st.error("Dataset tidak memiliki baris data yang valid.")
    st.stop()

pivot_df = build_pivot_data(raw_df)

if pivot_df.empty:
    st.error("Data tidak dapat diolah menjadi pasangan kurs beli dan jual.")
    st.stop()

all_currencies = sorted(pivot_df["base"].unique().tolist())
min_date = pivot_df["date"].min().date()
max_date = pivot_df["date"].max().date()

# ==============================================================================
# SIDEBAR FILTER
# ==============================================================================
with st.sidebar:
    render_html("""
    <div class="sidebar-header">
        <div style="font-size:.72rem;font-weight:800;letter-spacing:.08em;">
            PANEL KONTROL • PAGE 2
        </div>
        <div style="font-size:1.15rem;font-weight:800;margin-top:.3rem;">
            🎛️ Filter Data Kurs BI
        </div>
        <div style="font-size:.78rem;color:#718099;margin-top:.35rem;">
            Atur data yang ingin kamu eksplorasi.
        </div>
    </div>
    """)

    select_all = st.checkbox(
        f"Pilih semua {len(all_currencies)} mata uang",
        value=False,
    )

    default_selected = [
        c for c in ["USD", "EUR", "GBP", "SGD", "JPY"]
        if c in all_currencies
    ]

    selected_currencies = st.multiselect(
        "🌍 Mata Uang Asing",
        options=all_currencies,
        default=all_currencies if select_all else default_selected,
        format_func=lambda c: f"{c} — {CURRENCY_NAMES.get(c, c)}",
    )

    date_range = st.date_input(
        "📅 Rentang Tanggal",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )

    price_type_label = st.radio(
        "💱 Metrik Nilai Kurs",
        options=[
            "Kurs Tengah (Mid)",
            "Kurs Beli (Buy)",
            "Kurs Jual (Sell)",
        ],
        index=0,
    )

    metric_map = {
        "Kurs Tengah (Mid)": "mid",
        "Kurs Beli (Buy)": "buy",
        "Kurs Jual (Sell)": "sell",
    }

    selected_metric = metric_map[price_type_label]

    resolution = st.selectbox(
        "⏱️ Resolusi Waktu Grafik",
        options=["Mingguan", "Bulanan", "Harian"],
        index=0,
    )

    normalize_mode = st.toggle(
        "📐 Samakan Skala (Indeks Awal = 100)",
        value=True,
        help="Memudahkan perbandingan tren mata uang dengan nominal berbeda.",
    )

    st.markdown("---")

    src_name = csv_path.name if csv_path else "File Unggahan"

    st.caption(
        f"📁 Sumber: `{src_name}`  \n"
        f"📊 Total dataset: **{len(raw_df):,}** baris  \n"
        f"🗓️ Periode: `{min_date}` s.d. `{max_date}`"
    )

# ==============================================================================
# VALIDASI FILTER
# ==============================================================================
if not selected_currencies:
    st.warning("Pilih minimal satu mata uang pada panel filter.")
    st.stop()

if isinstance(date_range, (list, tuple)) and len(date_range) == 2:
    start_date, end_date = date_range
elif isinstance(date_range, (list, tuple)) and len(date_range) == 1:
    start_date = end_date = date_range[0]
else:
    start_date = end_date = date_range

if start_date > end_date:
    start_date, end_date = end_date, start_date

filtered_raw = raw_df.loc[
    raw_df["base"].isin(selected_currencies)
    & (raw_df["date"].dt.date >= start_date)
    & (raw_df["date"].dt.date <= end_date)
].copy()

filtered_pivot = pivot_df.loc[
    pivot_df["base"].isin(selected_currencies)
    & (pivot_df["date"].dt.date >= start_date)
    & (pivot_df["date"].dt.date <= end_date)
].copy()

if filtered_pivot.empty:
    st.warning(
        "Tidak ada data pada rentang tanggal tersebut. "
        "Silakan perluas filter tanggal atau pilih mata uang lain."
    )
    st.stop()

# ==============================================================================
# HERO BANNER
# ==============================================================================
render_html(f"""
<div class="hero-banner">
    <div class="hero-badge">PAGE 2 • EKSPLORASI DATA</div>
    <div class="hero-title">💱 Dataset Kurs Transaksi Bank Indonesia</div>
    <p class="hero-subtitle">
        Eksplorasi interaktif nilai tukar <strong>{len(all_currencies)} mata uang asing terhadap Rupiah (IDR)</strong>.
        Analisis kurs beli (<em>buy</em>), kurs jual (<em>sell</em>),
        kurs tengah (<em>mid</em>), serta <em>spread</em> transaksi.
        Periode data: <strong>{min_date.strftime("%d %b %Y")}</strong>
        hingga <strong>{max_date.strftime("%d %b %Y")}</strong>.
    </p>
</div>
""")

# ==============================================================================
# KPI CARDS
# ==============================================================================
total_days = filtered_pivot["date"].nunique()
avg_spread_pct = filtered_pivot["spread_pct"].mean()

if pd.isna(avg_spread_pct):
    avg_spread_pct = 0

k1, k2, k3, k4 = st.columns(4)

kpi_data = [
    (
        k1, "kpi-blue", "📦 TOTAL BARIS",
        f"{len(filtered_raw):,}",
        f"Dari {len(raw_df):,} baris dataset penuh",
    ),
    (
        k2, "kpi-purple", "🌍 MATA UANG AKTIF",
        f"{len(selected_currencies)} / {len(all_currencies)}",
        "Mata uang acuan: IDR",
    ),
    (
        k3, "kpi-green", "📅 HARI PERDAGANGAN",
        f"{total_days:,} hari",
        f"{filtered_pivot['date'].min():%d %b %Y} – {filtered_pivot['date'].max():%d %b %Y}",
    ),
    (
        k4, "kpi-orange", "⚡ RATA-RATA SPREAD",
        f"{avg_spread_pct:.2f}%",
        "Selisih kurs jual dan kurs beli",
    ),
]

for col, css_class, label, value, note in kpi_data:
    with col:
        render_html(f"""
        <div class="kpi-card {css_class}">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-note">{note}</div>
        </div>
        """)

# ==============================================================================
# CHIP MATA UANG TERPILIH
# ==============================================================================
preview_chips = "".join(
    f'<span class="currency-chip">{code} • {CURRENCY_NAMES.get(code, code)}</span>'
    for code in sorted(selected_currencies)[:12]
)

if len(selected_currencies) > 12:
    preview_chips += (
        f'<span class="currency-chip">+{len(selected_currencies) - 12} mata uang lainnya</span>'
    )

render_html(f'<div class="chip-row">{preview_chips}</div>')

# ==============================================================================
# TAB NAVIGASI
# ==============================================================================
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Visualisasi Tren",
    "🗂️ Tabel Data Interaktif",
    "📈 Statistik & Kualitas Data",
    "ℹ️ Kamus Dataset",
])

# ==============================================================================
# TAB 1 - VISUALISASI TREN
# ==============================================================================
with tab1:
    render_html(
        f'<div class="section-pill">📈 Tren Pergerakan {price_type_label} ({resolution})</div>'
    )

    chart_res = resolution

    if resolution == "Harian" and len(filtered_pivot) > 15000:
        st.info(
            "Data harian cukup besar. Grafik otomatis diringkas ke mingguan "
            "agar lebih ringan."
        )
        chart_res = "Mingguan"

    chart_df = aggregate_for_chart(
        filtered_pivot, chart_res
    ).sort_values(["base", "date"])

    if normalize_mode:
        first_vals = chart_df.groupby("base")[selected_metric].transform("first")

        chart_df["plot_value"] = np.where(
            first_vals > 0,
            (chart_df[selected_metric] / first_vals) * 100,
            np.nan,
        )

        y_title = "Indeks Performa (Awal Periode = 100)"
        y_format = ".1f"

    else:
        chart_df["plot_value"] = chart_df[selected_metric]
        y_title = f"Nilai {price_type_label} (IDR)"
        y_format = ",.2f"

    line_chart = (
        alt.Chart(chart_df)
        .mark_line(strokeWidth=2.7)
        .encode(
            x=alt.X("date:T", title="Tanggal"),
            y=alt.Y(
                "plot_value:Q",
                title=y_title,
                scale=alt.Scale(zero=False),
            ),
            color=alt.Color(
                "base:N",
                title="Mata Uang",
                scale=alt.Scale(range=PASTEL_PALETTE),
            ),
            tooltip=[
                alt.Tooltip("date:T", title="Tanggal", format="%d %b %Y"),
                alt.Tooltip("base:N", title="Kode"),
                alt.Tooltip("currency_name:N", title="Nama"),
                alt.Tooltip(
                    f"{selected_metric}:Q",
                    title="Nilai (IDR)",
                    format=",.4f",
                ),
                alt.Tooltip(
                    "spread_pct:Q",
                    title="Spread (%)",
                    format=".2f",
                ),
                alt.Tooltip(
                    "plot_value:Q",
                    title="Nilai Grafik",
                    format=y_format,
                ),
            ],
        )
        .properties(height=390, background="transparent")
        .interactive()
    )

    st.altair_chart(line_chart, use_container_width=True)

    if normalize_mode:
        st.caption(
            "💡 Nilai indeks di atas 100 menunjukkan kenaikan dibanding awal periode, "
            "sedangkan nilai di bawah 100 menunjukkan penurunan."
        )

    c_left, c_right = st.columns(2)

    # Perubahan kurs
    with c_left:
        render_html(
            '<div class="section-pill">🏆 Perubahan Kurs Awal → Akhir (%)</div>'
        )

        change_rows = []

        for code, grp in filtered_pivot.sort_values("date").groupby("base"):
            valid = grp[selected_metric].dropna()

            if len(valid) < 1:
                continue

            v_start = valid.iloc[0]
            v_end = valid.iloc[-1]

            pct = (
                ((v_end - v_start) / v_start) * 100
                if v_start > 0 else 0
            )

            change_rows.append({
                "base": code,
                "currency_name": CURRENCY_NAMES.get(code, code),
                "change_pct": pct,
                "direction": (
                    "Menguat vs IDR" if pct >= 0 else "Melemah vs IDR"
                ),
            })

        change_df = pd.DataFrame(change_rows)

        if not change_df.empty:
            change_chart = (
                alt.Chart(change_df)
                .mark_bar(cornerRadiusEnd=7, size=22)
                .encode(
                    x=alt.X("change_pct:Q", title="Perubahan (%)"),
                    y=alt.Y("base:N", sort="-x", title="Mata Uang"),
                    color=alt.Color(
                        "direction:N",
                        title="Arah",
                        scale=alt.Scale(
                            domain=["Menguat vs IDR", "Melemah vs IDR"],
                            range=["#91C7B3", "#D9A9C5"],
                        ),
                    ),
                    tooltip=[
                        alt.Tooltip("base:N", title="Kode"),
                        alt.Tooltip("currency_name:N", title="Nama"),
                        alt.Tooltip(
                            "change_pct:Q",
                            title="Perubahan (%)",
                            format="+.2f",
                        ),
                    ],
                )
                .properties(
                    height=max(280, len(change_df) * 26),
                    background="transparent",
                )
            )

            st.altair_chart(change_chart, use_container_width=True)

    # Rata-rata spread
    with c_right:
        render_html(
            '<div class="section-pill">🔥 Rata-rata Spread Jual–Beli (%)</div>'
        )

        spread_df = (
            filtered_pivot.groupby(
                ["base", "currency_name"], as_index=False
            )["spread_pct"]
            .mean()
            .sort_values("spread_pct", ascending=False)
        )

        spread_chart = (
            alt.Chart(spread_df)
            .mark_bar(cornerRadiusEnd=7, size=22)
            .encode(
                x=alt.X("spread_pct:Q", title="Rata-rata Spread (%)"),
                y=alt.Y("base:N", sort="-x", title="Mata Uang"),
                color=alt.Color(
                    "spread_pct:Q",
                    title="Spread %",
                    scale=alt.Scale(
                        range=["#DCEFE7", "#91B8AE", "#829FC5"]
                    ),
                    legend=None,
                ),
                tooltip=[
                    alt.Tooltip("base:N", title="Kode"),
                    alt.Tooltip("currency_name:N", title="Nama"),
                    alt.Tooltip(
                        "spread_pct:Q",
                        title="Rata-rata Spread (%)",
                        format=".3f",
                    ),
                ],
            )
            .properties(
                height=max(280, len(spread_df) * 26),
                background="transparent",
            )
        )

        st.altair_chart(spread_chart, use_container_width=True)

    # Snapshot kurs terbaru
    latest_date = filtered_pivot["date"].max()
    latest_df = filtered_pivot[
        filtered_pivot["date"] == latest_date
    ].sort_values("base")

    render_html(
        f'<div class="section-pill">🕒 Snapshot Kurs Terbaru ({latest_date.strftime("%d %B %Y")})</div>'
    )

    snap_cols = st.columns(min(5, len(latest_df)))

    for idx, (_, row) in enumerate(latest_df.head(5).iterrows()):
        with snap_cols[idx]:
            st.metric(
                label=f"{row['base']} / IDR",
                value=format_idr(row["mid"]),
                delta=(
                    f"Spread {row['spread_pct']:.2f}%"
                    if pd.notna(row["spread_pct"])
                    else "Spread tidak tersedia"
                ),
                delta_color="off",
            )

    if len(latest_df) > 5:
        st.caption(
            f"Menampilkan 5 dari {len(latest_df)} mata uang aktif. "
            "Data lengkap tersedia pada tab Tabel Data Interaktif."
        )

    # Heatmap tahunan
    heat_df = filtered_pivot.copy()
    heat_df["year"] = heat_df["date"].dt.year

    yearly_heat = heat_df.groupby(
        ["year", "base"], as_index=False
    )["mid"].mean()

    if yearly_heat["year"].nunique() > 1:
        render_html(
            '<div class="section-pill">🗺️ Heatmap Indeks Rata-rata Tahunan</div>'
        )

        yearly_heat = yearly_heat.sort_values(["base", "year"])

        first_yr_val = yearly_heat.groupby("base")["mid"].transform("first")

        yearly_heat["idx"] = np.where(
            first_yr_val > 0,
            (yearly_heat["mid"] / first_yr_val) * 100,
            np.nan,
        )

        heatmap_chart = (
            alt.Chart(yearly_heat)
            .mark_rect(
                cornerRadius=5,
                stroke="#FFFFFF",
                strokeWidth=1,
            )
            .encode(
                x=alt.X("year:O", title="Tahun"),
                y=alt.Y("base:N", title="Mata Uang"),
                color=alt.Color(
                    "idx:Q",
                    title="Indeks",
                    scale=alt.Scale(
                        range=["#E8DFF1", "#C7D7E9", "#91C7B3", "#829FC5"]
                    ),
                ),
                tooltip=[
                    alt.Tooltip("base:N", title="Mata Uang"),
                    alt.Tooltip("year:O", title="Tahun"),
                    alt.Tooltip(
                        "mid:Q",
                        title="Rata-rata (IDR)",
                        format=",.2f",
                    ),
                    alt.Tooltip(
                        "idx:Q",
                        title="Indeks (Tahun Awal = 100)",
                        format=".1f",
                    ),
                ],
            )
            .properties(
                height=max(220, len(selected_currencies) * 28),
                background="transparent",
            )
        )

        st.altair_chart(heatmap_chart, use_container_width=True)


# ==============================================================================
# TAB 2 - TABEL DATA INTERAKTIF
# ==============================================================================
with tab2:
    render_html(
        '<div class="section-pill">🗂️ Eksplorasi Tabel Data Kurs BI</div>'
    )

    col_opt1, col_opt2, col_opt3 = st.columns([1.6, 1.4, 1.0])

    with col_opt1:
        table_format = st.radio(
            "Tampilan Format Tabel",
            options=[
                "Ringkas (Buy, Sell, Mid, Spread)",
                "Asli CSV (date, base, quote, type, value)",
            ],
            horizontal=True,
        )

    with col_opt2:
        search_text = st.text_input(
            "🔎 Cari cepat (kode / tanggal / nama)",
            placeholder="Contoh: USD atau 2026-12",
        )

    with col_opt3:
        max_rows_show = st.selectbox(
            "Batas baris tampil",
            options=[100, 500, 1000, 5000],
            index=1,
        )

    if table_format.startswith("Ringkas"):
        display_df = filtered_pivot[
            [
                "date", "base", "currency_name", "quote",
                "buy", "sell", "mid", "spread", "spread_pct",
            ]
        ].sort_values(
            ["date", "base"],
            ascending=[False, True],
        )

        if search_text.strip():
            q = search_text.strip().lower()

            mask_q = (
                display_df["base"].str.lower().str.contains(
                    q, na=False, regex=False
                )
                | display_df["currency_name"].str.lower().str.contains(
                    q, na=False, regex=False
                )
                | display_df["date"].dt.strftime("%Y-%m-%d").str.contains(
                    q, na=False, regex=False
                )
            )

            display_df = display_df[mask_q]

        st.dataframe(
            display_df.head(max_rows_show),
            use_container_width=True,
            hide_index=True,
            column_config={
                "date": st.column_config.DateColumn(
                    "Tanggal", format="YYYY-MM-DD"
                ),
                "base": st.column_config.TextColumn("Kode"),
                "currency_name": st.column_config.TextColumn(
                    "Nama Mata Uang"
                ),
                "quote": st.column_config.TextColumn("Quote"),
                "buy": st.column_config.NumberColumn(
                    "Kurs Beli (IDR)", format="%.4f"
                ),
                "sell": st.column_config.NumberColumn(
                    "Kurs Jual (IDR)", format="%.4f"
                ),
                "mid": st.column_config.NumberColumn(
                    "Kurs Tengah (IDR)", format="%.4f"
                ),
                "spread": st.column_config.NumberColumn(
                    "Spread (IDR)", format="%.4f"
                ),
                "spread_pct": st.column_config.ProgressColumn(
                    "Spread (%)",
                    format="%.2f%%",
                    min_value=0.0,
                    max_value=safe_max_spread(display_df["spread_pct"]),
                ),
            },
        )

        export_df = display_df
        export_name = "bi_kurs_ringkas_terfilter.csv"

    else:
        display_raw = filtered_raw.sort_values(
            ["date", "base", "type"],
            ascending=[False, True, True],
        ).copy()

        if search_text.strip():
            q = search_text.strip().lower()

            mask_q = (
                display_raw["base"].str.lower().str.contains(
                    q, na=False, regex=False
                )
                | display_raw["type"].str.lower().str.contains(
                    q, na=False, regex=False
                )
                | display_raw["date"].dt.strftime("%Y-%m-%d").str.contains(
                    q, na=False, regex=False
                )
            )

            display_raw = display_raw[mask_q]

        st.dataframe(
            display_raw.head(max_rows_show),
            use_container_width=True,
            hide_index=True,
            column_config={
                "date": st.column_config.DateColumn(
                    "date", format="YYYY-MM-DD"
                ),
                "base": st.column_config.TextColumn("base"),
                "quote": st.column_config.TextColumn("quote"),
                "type": st.column_config.TextColumn("type"),
                "value": st.column_config.NumberColumn(
                    "value (IDR)", format="%.4f"
                ),
            },
        )

        export_df = display_raw
        export_name = "bi_kurs_asli_terfilter.csv"

    st.caption(
        f"Menampilkan **{min(len(export_df), max_rows_show):,}** "
        f"dari **{len(export_df):,}** baris hasil filter/pencarian."
    )

    st.download_button(
        label="⬇️ Unduh Data Terfilter (.csv)",
        data=export_df.to_csv(index=False).encode("utf-8"),
        file_name=export_name,
        mime="text/csv",
        type="primary",
    )


# ==============================================================================
# TAB 3 - STATISTIK & KUALITAS DATA
# ==============================================================================
with tab3:
    render_html(
        '<div class="section-pill">✅ Audit Kualitas Dataset Penuh (bi.csv)</div>'
    )

    missing_total = int(raw_df.isna().sum().sum())

    dup_total = int(
        raw_df.duplicated(
            subset=["date", "base", "quote", "type"]
        ).sum()
    )

    non_pos = int(
        (raw_df["value"].dropna() <= 0).sum()
    )

    unpaired = int(
        pivot_df[["buy", "sell"]].isna().sum().sum()
    )

    q1, q2, q3, q4 = st.columns(4)

    quality_items = [
        (
            q1, "Missing Values", missing_total,
            "#DCEFE7" if missing_total == 0 else "#F5D9D7",
        ),
        (
            q2, "Baris Duplikat", dup_total,
            "#DCE8F7" if dup_total == 0 else "#F5D9D7",
        ),
        (
            q3, "Nilai ≤ 0", non_pos,
            "#E8DFF1" if non_pos == 0 else "#F5D9D7",
        ),
        (
            q4, "Buy/Sell Hilang", unpaired,
            "#F7E5D9" if unpaired == 0 else "#F5D9D7",
        ),
    ]

    for col, label, value, bg in quality_items:
        with col:
            render_html(f"""
            <div class="quality-badge" style="background:{bg};">
                <div style="font-size:.78rem;color:#718099;">{label}</div>
                <div style="font-size:1.8rem;color:#43536B;margin-top:.35rem;">
                    {value:,}
                </div>
            </div>
            """)

    render_html(
        '<div class="section-pill">📊 Statistik Kurs Tengah (Mid) per Mata Uang</div>'
    )

    stats_list = []

    for code, grp in filtered_pivot.sort_values("date").groupby("base"):
        valid_mid = grp["mid"].dropna()

        if valid_mid.empty:
            continue

        first_mid = valid_mid.iloc[0]
        last_mid = valid_mid.iloc[-1]

        pct_change = (
            ((last_mid - first_mid) / first_mid) * 100
            if first_mid > 0 else np.nan
        )

        stats_list.append({
            "Kode": code,
            "Nama Mata Uang": CURRENCY_NAMES.get(code, code),
            "Observasi": int(len(grp)),
            "Mulai": grp["date"].min().date(),
            "Akhir": grp["date"].max().date(),
            "Min (IDR)": float(valid_mid.min()),
            "Rata-rata (IDR)": float(valid_mid.mean()),
            "Median (IDR)": float(valid_mid.median()),
            "Max (IDR)": float(valid_mid.max()),
            "Std Dev": float(valid_mid.std()),
            "Spread Rata-rata (%)": float(grp["spread_pct"].mean()),
            "Perubahan (%)": float(pct_change),
        })

    stats_df = pd.DataFrame(stats_list)

    st.dataframe(
        stats_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Mulai": st.column_config.DateColumn(
                "Mulai", format="YYYY-MM-DD"
            ),
            "Akhir": st.column_config.DateColumn(
                "Akhir", format="YYYY-MM-DD"
            ),
            "Min (IDR)": st.column_config.NumberColumn(format="%.4f"),
            "Rata-rata (IDR)": st.column_config.NumberColumn(format="%.4f"),
            "Median (IDR)": st.column_config.NumberColumn(format="%.4f"),
            "Max (IDR)": st.column_config.NumberColumn(format="%.4f"),
            "Std Dev": st.column_config.NumberColumn(format="%.4f"),
            "Spread Rata-rata (%)": st.column_config.ProgressColumn(
                "Spread Rata-rata (%)",
                format="%.2f%%",
                min_value=0.0,
                max_value=safe_max_spread(
                    stats_df["Spread Rata-rata (%)"]
                ) if not stats_df.empty else 2.0,
            ),
            "Perubahan (%)": st.column_config.NumberColumn(
                format="%.2f%%"
            ),
        },
    )

    st.download_button(
        label="⬇️ Unduh Tabel Statistik (.csv)",
        data=stats_df.to_csv(index=False).encode("utf-8"),
        file_name="bi_statistik_mata_uang.csv",
        mime="text/csv",
    )

    # Deteksi mata uang yang mulai tercatat belakangan
    late_starters = (
        pivot_df.groupby("base")["date"]
        .min()
        .loc[lambda s: s.dt.date > min_date]
        .sort_values()
    )

    if not late_starters.empty:
        notes = ", ".join(
            f"**{code}** (`{dt.strftime('%Y-%m-%d')}`)"
            for code, dt in late_starters.items()
        )

        st.info(
            f"📌 **Catatan Cakupan Tanggal:** Tanggal awal dataset adalah "
            f"`{min_date}`. Mata uang yang mulai tercatat setelahnya: {notes}."
        )


# ==============================================================================
# TAB 4 - KAMUS DATASET
# ==============================================================================
with tab4:
    render_html(
        '<div class="section-pill">📖 Kamus Kolom Dataset (bi.csv)</div>'
    )

    col_cards = [
        (
            "date",
            "Tanggal pencatatan kurs transaksi Bank Indonesia (format YYYY-MM-DD).",
            "linear-gradient(135deg,#DCE8F7,#C8D8EC)",
        ),
        (
            "base",
            "Kode ISO mata uang asing yang dikonversi, misalnya USD, EUR, dan JPY.",
            "linear-gradient(135deg,#E8DFF1,#D8C9E9)",
        ),
        (
            "quote",
            "Mata uang acuan atau tujuan konversi. Pada dataset ini menggunakan IDR.",
            "linear-gradient(135deg,#DCEFE7,#C4E2D6)",
        ),
        (
            "type",
            "Jenis kuotasi kurs, yaitu buy (kurs beli BI) dan sell (kurs jual BI).",
            "linear-gradient(135deg,#F7E5D9,#F1D3C2)",
        ),
        (
            "value",
            "Besaran nilai tukar satu unit mata uang asing terhadap Rupiah (IDR).",
            "linear-gradient(135deg,#E7E3F1,#D9A9C5)",
        ),
    ]

    dc = st.columns(2)

    for idx, (col_name, col_desc, gradient) in enumerate(col_cards):
        with dc[idx % 2]:
            render_html(f"""
            <div class="dict-card" style="background:{gradient};">
                <div class="dict-title">🔹 {col_name}</div>
                <p class="dict-desc">{col_desc}</p>
            </div>
            """)

    render_html(
        '<div class="section-pill">🌐 Daftar Mata Uang dalam Dataset</div>'
    )

    meta_rows = []

    for code, grp in pivot_df.groupby("base"):
        ordered = grp.sort_values("date")

        meta_rows.append({
            "Kode": code,
            "Nama Mata Uang": CURRENCY_NAMES.get(code, code),
            "Tanggal Awal": ordered["date"].min().strftime("%Y-%m-%d"),
            "Tanggal Akhir": ordered["date"].max().strftime("%Y-%m-%d"),
            "Jumlah Hari": int(len(ordered)),
            "Kurs Tengah Terakhir": round(
                float(ordered["mid"].iloc[-1]), 4
            ) if pd.notna(ordered["mid"].iloc[-1]) else np.nan,
        })

    st.dataframe(
        pd.DataFrame(meta_rows),
        use_container_width=True,
        hide_index=True,
    )

    with st.expander("🔍 Lihat Tipe Data dan Contoh Baris Raw CSV"):
        st.write("**Tipe Data Kolom (`raw_df.dtypes`)**")

        dtype_df = pd.DataFrame({
            "Kolom": raw_df.columns,
            "Tipe Data": [str(t) for t in raw_df.dtypes],
        })

        st.dataframe(
            dtype_df,
            use_container_width=True,
            hide_index=True,
        )

        p1, p2 = st.columns(2)

        with p1:
            st.write("**5 Baris Pertama (`head`)**")
            st.dataframe(
                raw_df.head(5),
                use_container_width=True,
                hide_index=True,
            )

        with p2:
            st.write("**5 Baris Terakhir (`tail`)**")
            st.dataframe(
                raw_df.tail(5),
                use_container_width=True,
                hide_index=True,
            )


# ==============================================================================
# FOOTER
# ==============================================================================
render_html("""
<div class="footer-note">
    <strong>PAGE 2 — DATA KURS TRANSAKSI BANK INDONESIA</strong><br>
    Interactive Economic Dashboard • Built with Streamlit & Altair
</div>
""")
