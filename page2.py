#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:35
# Distributed under terms of the MIT license.

"""

"""

from pathlib import Path
import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

# Konfigurasi halaman (aman dipakai di pages/, st.navigation(), maupun standalone)
try:
    st.set_page_config(
        page_title="Eksplorasi Data | Kurs BI (IDR)",
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded",
    )
except Exception:
    pass

# Nonaktifkan batas default 5.000 baris Altair
alt.data_transformers.disable_max_rows()

# ==============================================================================
# KAMUS MATA UANG & PALET WARNA CERAH (25 WARNA UNIK)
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

VIBRANT_PALETTE = [
    "#0EA5E9", "#F43F5E", "#10B981", "#F59E0B", "#8B5CF6",
    "#EC4899", "#06B6D4", "#84CC16", "#F97316", "#6366F1",
    "#14B8A6", "#E11D48", "#3B82F6", "#A855F7", "#22C55E",
    "#D946EF", "#EAB308", "#0284C7", "#FB7185", "#059669",
    "#EA580C", "#4F46E5", "#0D9488", "#DC2626", "#65A30D",
]


def render_html(html: str) -> None:
    """Render HTML tanpa spasi menjorok agar tidak terbaca sebagai blok kode Markdown."""
    cleaned = "\n".join(line.strip() for line in html.splitlines() if line.strip())
    st.markdown(cleaned, unsafe_allow_html=True)


# ==============================================================================
# CUSTOM CSS (TAMPILAN MODERN, BERWARNA, DAN RAPI)
# ==============================================================================
render_html(
    """
    <style>
        .hero-banner {
            background: linear-gradient(125deg, #0F172A 0%, #1D4ED8 38%, #0EA5E9 72%, #10B981 100%);
            padding: 1.9rem 2.1rem;
            border-radius: 20px;
            color: #FFFFFF;
            box-shadow: 0 14px 30px rgba(14, 165, 233, 0.28);
            margin-bottom: 1.3rem;
            border: 1px solid rgba(255, 255, 255, 0.18);
        }
        .hero-badge {
            display: inline-block;
            background: rgba(255, 255, 255, 0.2);
            color: #F8FAFC;
            font-size: 0.76rem;
            font-weight: 700;
            letter-spacing: 0.06em;
            text-transform: uppercase;
            padding: 0.3rem 0.85rem;
            border-radius: 999px;
            margin-bottom: 0.65rem;
            border: 1px solid rgba(255, 255, 255, 0.3);
        }
        .hero-title {
            font-size: 2rem;
            font-weight: 800;
            margin: 0 0 0.45rem 0;
            line-height: 1.2;
            color: #FFFFFF;
        }
        .hero-subtitle {
            font-size: 0.96rem;
            margin: 0;
            color: rgba(248, 250, 252, 0.93);
            line-height: 1.55;
        }
        .kpi-card {
            border-radius: 16px;
            padding: 1.1rem 1.25rem;
            color: #FFFFFF;
            box-shadow: 0 10px 20px rgba(15, 23, 42, 0.14);
            margin-bottom: 0.75rem;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        .kpi-card:hover {
            transform: translateY(-3px);
            box-shadow: 0 14px 26px rgba(15, 23, 42, 0.22);
        }
        .kpi-blue   { background: linear-gradient(135deg, #2563EB, #06B6D4); }
        .kpi-purple { background: linear-gradient(135deg, #7C3AED, #EC4899); }
        .kpi-green  { background: linear-gradient(135deg, #059669, #34D399); }
        .kpi-orange { background: linear-gradient(135deg, #EA580C, #F59E0B); }
        .kpi-label {
            font-size: 0.76rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            opacity: 0.92;
            margin-bottom: 0.25rem;
        }
        .kpi-value {
            font-size: 1.5rem;
            font-weight: 800;
            line-height: 1.2;
            margin: 0;
        }
        .kpi-note {
            font-size: 0.78rem;
            opacity: 0.92;
            margin-top: 0.3rem;
        }
        .section-pill {
            display: inline-block;
            background: linear-gradient(90deg, #EFF6FF, #ECFDF5);
            color: #0F172A;
            border-left: 5px solid #0EA5E9;
            padding: 0.48rem 1rem;
            border-radius: 10px;
            font-weight: 700;
            font-size: 1.02rem;
            margin: 0.4rem 0 0.85rem 0;
        }
        .dict-card {
            border-radius: 14px;
            padding: 1rem 1.15rem;
            color: #FFFFFF;
            margin-bottom: 0.8rem;
            box-shadow: 0 6px 14px rgba(15, 23, 42, 0.12);
        }
        .dict-title {
            font-family: monospace;
            font-size: 1.05rem;
            font-weight: 800;
            margin-bottom: 0.25rem;
        }
        .dict-desc {
            font-size: 0.88rem;
            line-height: 1.45;
            margin: 0;
            opacity: 0.96;
        }
        .chip-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.45rem;
            margin: 0.45rem 0 0.95rem 0;
        }
        .currency-chip {
            background: linear-gradient(135deg, #EEF2FF, #E0F2FE);
            color: #1E3A8A;
            border: 1px solid #BFDBFE;
            padding: 0.26rem 0.7rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 700;
        }
        .quality-badge {
            border-radius: 14px;
            padding: 0.9rem 1rem;
            text-align: center;
            color: #FFFFFF;
            font-weight: 700;
            margin-bottom: 0.65rem;
            box-shadow: 0 6px 16px rgba(15, 23, 42, 0.12);
        }
        .sidebar-header {
            background: linear-gradient(135deg, #1E3A8A, #0EA5E9);
            padding: 1rem;
            border-radius: 14px;
            color: #FFFFFF;
            margin-bottom: 1rem;
        }
        .footer-note {
            text-align: center;
            font-size: 0.82rem;
            color: #64748B;
            padding: 1.2rem 0 0.4rem 0;
        }
    </style>
    """
)


# ==============================================================================
# FUNGSI BANTU & PEMUATAN DATA
# ==============================================================================
def find_data_file(filename: str = "bi.csv"):
    """Cari file bi.csv di folder kerja aktif, sejajar script, atau folder induk."""
    script_dir = Path(__file__).resolve().parent
    for path in (Path(filename), script_dir / filename, script_dir.parent / filename):
        if path.exists():
            return path
    return None


@st.cache_data(show_spinner="Memuat dan menyiapkan data Kurs BI...")
def load_raw_data(source) -> pd.DataFrame:
    df = pd.read_csv(source)
    df["date"] = pd.to_datetime(df["date"])
    df["base"] = df["base"].astype(str).str.strip().str.upper()
    df["quote"] = df["quote"].astype(str).str.strip().str.upper()
    df["type"] = df["type"].astype(str).str.strip().str.lower()
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    return df.sort_values(["date", "base", "type"]).reset_index(drop=True)


@st.cache_data(show_spinner=False)
def build_pivot_data(df: pd.DataFrame) -> pd.DataFrame:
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
    pivot["mid"] = (pivot["buy"] + pivot["sell"]) / 2.0
    pivot["spread"] = pivot["sell"] - pivot["buy"]
    pivot["spread_pct"] = np.where(
        pivot["mid"] > 0, (pivot["spread"] / pivot["mid"]) * 100.0, np.nan
    )
    pivot["currency_name"] = pivot["base"].map(CURRENCY_NAMES).fillna(pivot["base"])
    return pivot.sort_values(["date", "base"]).reset_index(drop=True)


def format_idr(value: float) -> str:
    """Format Rupiah adaptif untuk nilai kecil (VND/LAK) maupun besar (KWD)."""
    if pd.isna(value):
        return "-"
    formatted = f"{value:,.4f}" if abs(value) < 10 else f"{value:,.2f}"
    return "Rp " + formatted.replace(",", "X").replace(".", ",").replace("X", ".")


def safe_max_spread(series: pd.Series) -> float:
    if series.empty:
        return 2.0
    val = series.max()
    return float(val) if pd.notna(val) and val > 0 else 2.0


def aggregate_for_chart(pivot_df: pd.DataFrame, resolution: str) -> pd.DataFrame:
    """Agregasi aman di semua versi Pandas (1.x, 2.x, 3.x)."""
    d = pivot_df.copy()
    num_cols = ["buy", "sell", "mid", "spread", "spread_pct"]
    if resolution == "Mingguan":
        d["date"] = d["date"].dt.to_period("W").dt.start_time
        return d.groupby(["date", "base", "currency_name"], as_index=False)[num_cols].mean()
    if resolution == "Bulanan":
        d["date"] = d["date"].dt.to_period("M").dt.to_timestamp()
        return d.groupby(["date", "base", "currency_name"], as_index=False)[num_cols].mean()
    return d[["date", "base", "currency_name"] + num_cols].copy()


# ==============================================================================
# BACA FILE CSV (OTOMATIS + FALLBACK UPLOAD)
# ==============================================================================
csv_path = find_data_file("bi.csv")

if csv_path is not None:
    raw_df = load_raw_data(str(csv_path))
else:
    st.warning("File `bi.csv` belum ditemukan otomatis di folder proyek. Silakan unggah manual di bawah ini:")
    uploaded = st.file_uploader("Unggah file bi.csv", type=["csv"])
    if uploaded is None:
        st.info("Letakkan `bi.csv` sejajar dengan `app.py` atau di dalam folder `pages/` agar terbaca otomatis.")
        st.stop()
    raw_df = load_raw_data(uploaded)

pivot_df = build_pivot_data(raw_df)
all_currencies = sorted(pivot_df["base"].unique().tolist())
min_date = pivot_df["date"].min().date()
max_date = pivot_df["date"].max().date()

# ==============================================================================
# SIDEBAR FILTER INTERAKTIF
# ==============================================================================
with st.sidebar:
    render_html(
        """
        <div class="sidebar-header">
            <div style="font-size:0.74rem;font-weight:700;opacity:0.86;text-transform:uppercase;">
                Panel Kontrol • Page 2
            </div>
            <div style="font-size:1.15rem;font-weight:800;margin-top:0.15rem;">
                🎛️ Filter Data Kurs BI
            </div>
        </div>
        """
    )

    select_all = st.checkbox("Pilih semua 25 mata uang", value=False)
    default_selected = [c for c in ["USD", "EUR", "GBP", "SGD", "JPY"] if c in all_currencies]

    selected_currencies = st.multiselect(
        "🌍 Mata Uang Asing (Base)",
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
        "💱 Metrik Nilai Kurs (Grafik)",
        options=["Kurs Tengah (Mid)", "Kurs Beli (Buy)", "Kurs Jual (Sell)"],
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
        help="Mingguan & Bulanan membuat grafik jauh lebih cepat dan halus di JupyterLab.",
    )

    normalize_mode = st.toggle(
        "📐 Samakan Skala (Indeks Awal = 100)",
        value=True,
        help="Memudahkan perbandingan tren mata uang bernilai kecil (JPY/VND) dengan mata uang besar (GBP/KWD).",
    )

    st.markdown("---")
    src_name = csv_path.name if csv_path else "File Unggahan"
    st.caption(
        f"📁 Sumber aktif: `{src_name}`  \n"
        f"📊 Total dataset penuh: **{len(raw_df):,}** baris  \n"
        f"🗓️ Periode penuh: `{min_date}` s.d. `{max_date}`"
    )

# Validasi filter
if not selected_currencies:
    st.warning("⚠️ Pilih minimal **1 mata uang** pada panel filter di sebelah kiri untuk menampilkan data.")
    st.stop()

if isinstance(date_range, (list, tuple)) and len(date_range) == 2:
    start_date, end_date = date_range
elif isinstance(date_range, (list, tuple)) and len(date_range) == 1:
    start_date = end_date = date_range[0]
else:
    start_date = end_date = date_range

if start_date > end_date:
    start_date, end_date = end_date, start_date

# Filter dataset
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
    st.warning("Tidak ada data pada rentang tanggal tersebut. Silakan perluas filter tanggal atau mata uang.")
    st.stop()

# ==============================================================================
# HERO BANNER
# ==============================================================================
render_html(
    f"""
    <div class="hero-banner">
        <div class="hero-badge">Page 2 • Eksplorasi &amp; Profil Dataset</div>
        <div class="hero-title">💱 Dataset Kurs Transaksi Bank Indonesia (BI)</div>
        <p class="hero-subtitle">
            Eksplorasi interaktif nilai tukar harian <strong>{len(all_currencies)} mata uang asing terhadap Rupiah (IDR)</strong>
            mencakup kurs beli (<em>buy</em>), kurs jual (<em>sell</em>), kurs tengah (<em>mid</em>), serta analisis <em>spread</em>
            dari <strong>{min_date.strftime("%d %b %Y")}</strong> hingga <strong>{max_date.strftime("%d %b %Y")}</strong>.
        </p>
    </div>
    """
)

# ==============================================================================
# KARTU KPI UTAMA
# ==============================================================================
total_days = filtered_pivot["date"].nunique()
avg_spread_pct = filtered_pivot["spread_pct"].mean()

k1, k2, k3, k4 = st.columns(4)
with k1:
    render_html(
        f"""
        <div class="kpi-card kpi-blue">
            <div class="kpi-label">📦 Total Baris (Terfilter)</div>
            <div class="kpi-value">{len(filtered_raw):,}</div>
            <div class="kpi-note">dari {len(raw_df):,} baris ({len(filtered_pivot):,} pasang)</div>
        </div>
        """
    )
with k2:
    render_html(
        f"""
        <div class="kpi-card kpi-purple">
            <div class="kpi-label">🌍 Mata Uang Aktif</div>
            <div class="kpi-value">{len(selected_currencies)} / {len(all_currencies)}</div>
            <div class="kpi-note">Mata uang acuan (Quote): IDR</div>
        </div>
        """
    )
with k3:
    render_html(
        f"""
        <div class="kpi-card kpi-green">
            <div class="kpi-label">📅 Hari Perdagangan</div>
            <div class="kpi-value">{total_days:,} hari</div>
            <div class="kpi-note">{filtered_pivot["date"].min().strftime("%d %b %Y")} – {filtered_pivot["date"].max().strftime("%d %b %Y")}</div>
        </div>
        """
    )
with k4:
    render_html(
        f"""
        <div class="kpi-card kpi-orange">
            <div class="kpi-label">⚡ Rata-rata Spread</div>
            <div class="kpi-value">{avg_spread_pct:.2f}%</div>
            <div class="kpi-note">Selisih kurs jual vs beli</div>
        </div>
        """
    )

# Chip daftar mata uang terpilih
preview_chips = "".join(
    [
        f'<span class="currency-chip">{code} • {CURRENCY_NAMES.get(code, code)}</span>'
        for code in sorted(selected_currencies)[:12]
    ]
)
if len(selected_currencies) > 12:
    preview_chips += f'<span class="currency-chip">+{len(selected_currencies) - 12} mata uang lainnya</span>'
render_html(f'<div class="chip-row">{preview_chips}</div>')

# ==============================================================================
# TAB NAVIGASI UTAMA
# ==============================================================================
tab1, tab2, tab3, tab4 = st.tabs(
    [
        "📊 Visualisasi Tren",
        "🗂️ Tabel Data Interaktif",
        "📈 Statistik & Kualitas Data",
        "ℹ️ Kamus & Struktur Dataset",
    ]
)

# ------------------------------------------------------------------------------
# TAB 1: VISUALISASI TREN & PERBANDINGAN
# ------------------------------------------------------------------------------
with tab1:
    render_html(
        f'<div class="section-pill">📈 Tren Pergerakan {price_type_label} ({resolution})</div>'
    )

    chart_res = resolution
    if resolution == "Harian" and len(filtered_pivot) > 15000:
        st.info(
            "Titik data harian melebihi 15.000 baris sehingga grafik otomatis diringkas ke **Mingguan** "
            "agar tetap ringan di browser JupyterLab."
        )
        chart_res = "Mingguan"

    chart_df = aggregate_for_chart(filtered_pivot, chart_res).sort_values(["base", "date"])
    if normalize_mode:
        first_vals = chart_df.groupby("base")[selected_metric].transform("first")
        chart_df["plot_value"] = np.where(
            first_vals > 0, (chart_df[selected_metric] / first_vals) * 100.0, np.nan
        )
        y_title = "Indeks Performa (Awal Periode = 100)"
        y_format = ".1f"
    else:
        chart_df["plot_value"] = chart_df[selected_metric]
        y_title = f"Nilai {price_type_label} (IDR)"
        y_format = ",.2f"

    line_chart = (
        alt.Chart(chart_df)
        .mark_line(strokeWidth=2.4)
        .encode(
            x=alt.X("date:T", title="Tanggal"),
            y=alt.Y("plot_value:Q", title=y_title, scale=alt.Scale(zero=False)),
            color=alt.Color(
                "base:N",
                title="Mata Uang",
                scale=alt.Scale(range=VIBRANT_PALETTE),
            ),
            tooltip=[
                alt.Tooltip("date:T", title="Tanggal", format="%d %b %Y"),
                alt.Tooltip("base:N", title="Kode"),
                alt.Tooltip("currency_name:N", title="Nama"),
                alt.Tooltip(f"{selected_metric}:Q", title="Nilai (IDR)", format=",.4f"),
                alt.Tooltip("spread_pct:Q", title="Spread (%)", format=".2f"),
                alt.Tooltip("plot_value:Q", title="Nilai Grafik", format=y_format),
            ],
        )
        .properties(height=390, background="transparent")
        .interactive()
    )
    st.altair_chart(line_chart, use_container_width=True)

    if normalize_mode:
        st.caption(
            "💡 **Tips baca grafik:** Nilai **> 100** artinya mata uang asing menguat terhadap Rupiah dibanding awal periode; "
            "nilai **< 100** artinya melemah."
        )

    c_left, c_right = st.columns(2)

    with c_left:
        render_html('<div class="section-pill">🏆 Perubahan Kurs Awal → Akhir (%)</div>')
        change_rows = []
        for code, grp in filtered_pivot.sort_values("date").groupby("base"):
            v_start = grp[selected_metric].iloc[0]
            v_end = grp[selected_metric].iloc[-1]
            pct = ((v_end - v_start) / v_start) * 100.0 if v_start > 0 else 0.0
            change_rows.append(
                {
                    "base": code,
                    "currency_name": CURRENCY_NAMES.get(code, code),
                    "change_pct": pct,
                    "direction": "Menguat vs IDR" if pct >= 0 else "Melemah vs IDR",
                }
            )
        change_df = pd.DataFrame(change_rows).sort_values("change_pct", ascending=False)

        change_chart = (
            alt.Chart(change_df)
            .mark_bar(cornerRadiusEnd=6, size=22)
            .encode(
                x=alt.X("change_pct:Q", title="Perubahan (%)"),
                y=alt.Y("base:N", sort="-x", title="Mata Uang"),
                color=alt.Color(
                    "direction:N",
                    title="Arah",
                    scale=alt.Scale(
                        domain=["Menguat vs IDR", "Melemah vs IDR"],
                        range=["#10B981", "#F43F5E"],
                    ),
                ),
                tooltip=[
                    alt.Tooltip("base:N", title="Kode"),
                    alt.Tooltip("currency_name:N", title="Nama"),
                    alt.Tooltip("change_pct:Q", title="Perubahan (%)", format="+.2f"),
                ],
            )
            .properties(height=max(280, len(change_df) * 26), background="transparent")
        )
        st.altair_chart(change_chart, use_container_width=True)

    with c_right:
        render_html('<div class="section-pill">🔥 Rata-rata Spread Jual–Beli (%)</div>')
        spread_df = (
            filtered_pivot.groupby(["base", "currency_name"], as_index=False)["spread_pct"]
            .mean()
            .sort_values("spread_pct", ascending=False)
        )
        spread_chart = (
            alt.Chart(spread_df)
            .mark_bar(cornerRadiusEnd=6, size=22)
            .encode(
                x=alt.X("spread_pct:Q", title="Rata-rata Spread (%)"),
                y=alt.Y("base:N", sort="-x", title="Mata Uang"),
                color=alt.Color(
                    "spread_pct:Q",
                    title="Spread %",
                    scale=alt.Scale(scheme="magma", reverse=True),
                    legend=None,
                ),
                tooltip=[
                    alt.Tooltip("base:N", title="Kode"),
                    alt.Tooltip("currency_name:N", title="Nama"),
                    alt.Tooltip("spread_pct:Q", title="Rata-rata Spread (%)", format=".3f"),
                ],
            )
            .properties(height=max(280, len(spread_df) * 26), background="transparent")
        )
        st.altair_chart(spread_chart, use_container_width=True)

    # Snapshot kurs terbaru
    latest_date = filtered_pivot["date"].max()
    latest_df = filtered_pivot[filtered_pivot["date"] == latest_date].sort_values("base")
    render_html(
        f'<div class="section-pill">🕒 Snapshot Kurs Terbaru ({latest_date.strftime("%d %B %Y")})</div>'
    )
    snap_cols = st.columns(min(5, len(latest_df)))
    for idx, (_, row) in enumerate(latest_df.head(5).iterrows()):
        with snap_cols[idx]:
            st.metric(
                label=f"{row['base']} / IDR",
                value=format_idr(row["mid"]),
                delta=f"Spread {row['spread_pct']:.2f}%",
                delta_color="off",
            )
    if len(latest_df) > 5:
        st.caption(
            f"Menampilkan 5 kartu teratas dari {len(latest_df)} mata uang aktif. "
            "Data lengkap tersedia di tab **Tabel Data Interaktif**."
        )

    # Heatmap rata-rata tahunan
    heat_df = filtered_pivot.copy()
    heat_df["year"] = heat_df["date"].dt.year
    yearly_heat = heat_df.groupby(["year", "base"], as_index=False)["mid"].mean()
    if yearly_heat["year"].nunique() > 1:
        render_html('<div class="section-pill">🗺️ Peta Panas (Heatmap) Indeks Rata-rata Tahunan</div>')
        yearly_heat = yearly_heat.sort_values(["base", "year"])
        first_yr_val = yearly_heat.groupby("base")["mid"].transform("first")
        yearly_heat["idx"] = np.where(
            first_yr_val > 0, (yearly_heat["mid"] / first_yr_val) * 100.0, np.nan
        )
        heatmap_chart = (
            alt.Chart(yearly_heat)
            .mark_rect(cornerRadius=4, stroke="#FFFFFF", strokeWidth=1)
            .encode(
                x=alt.X("year:O", title="Tahun"),
                y=alt.Y("base:N", title="Mata Uang"),
                color=alt.Color(
                    "idx:Q",
                    title="Indeks",
                    scale=alt.Scale(scheme="turbo"),
                ),
                tooltip=[
                    alt.Tooltip("base:N", title="Mata Uang"),
                    alt.Tooltip("year:O", title="Tahun"),
                    alt.Tooltip("mid:Q", title="Rata-rata (IDR)", format=",.2f"),
                    alt.Tooltip("idx:Q", title="Indeks (Tahun Awal = 100)", format=".1f"),
                ],
            )
            .properties(height=max(220, len(selected_currencies) * 28), background="transparent")
        )
        st.altair_chart(heatmap_chart, use_container_width=True)


# ------------------------------------------------------------------------------
# TAB 2: TABEL DATA INTERAKTIF & UNDUH
# ------------------------------------------------------------------------------
with tab2:
    render_html('<div class="section-pill">🗂️ Eksplorasi Tabel Data Kurs BI</div>')

    col_opt1, col_opt2, col_opt3 = st.columns([1.6, 1.4, 1.0])
    with col_opt1:
        table_format = st.radio(
            "Tampilan Format Tabel",
            options=["Ringkas (Buy, Sell, Mid, Spread)", "Asli CSV (date, base, quote, type, value)"],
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
            ["date", "base", "currency_name", "quote", "buy", "sell", "mid", "spread", "spread_pct"]
        ].sort_values(["date", "base"], ascending=[False, True])
        if search_text.strip():
            q = search_text.strip().lower()
            mask_q = (
                display_df["base"].str.lower().str.contains(q, na=False, regex=False)
                | display_df["currency_name"].str.lower().str.contains(q, na=False, regex=False)
                | display_df["date"].dt.strftime("%Y-%m-%d").str.contains(q, na=False, regex=False)
            )
            display_df = display_df[mask_q]

        st.dataframe(
            display_df.head(max_rows_show),
            use_container_width=True,
            hide_index=True,
            column_config={
                "date": st.column_config.DateColumn("Tanggal", format="YYYY-MM-DD"),
                "base": st.column_config.TextColumn("Kode"),
                "currency_name": st.column_config.TextColumn("Nama Mata Uang"),
                "quote": st.column_config.TextColumn("Quote"),
                "buy": st.column_config.NumberColumn("Kurs Beli (IDR)", format="%.4f"),
                "sell": st.column_config.NumberColumn("Kurs Jual (IDR)", format="%.4f"),
                "mid": st.column_config.NumberColumn("Kurs Tengah (IDR)", format="%.4f"),
                "spread": st.column_config.NumberColumn("Spread (IDR)", format="%.4f"),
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
        display_raw = filtered_raw.sort_values(["date", "base", "type"], ascending=[False, True, True]).copy()
        if search_text.strip():
            q = search_text.strip().lower()
            mask_q = (
                display_raw["base"].str.lower().str.contains(q, na=False, regex=False)
                | display_raw["type"].str.lower().str.contains(q, na=False, regex=False)
                | display_raw["date"].dt.strftime("%Y-%m-%d").str.contains(q, na=False, regex=False)
            )
            display_raw = display_raw[mask_q]

        st.dataframe(
            display_raw.head(max_rows_show),
            use_container_width=True,
            hide_index=True,
            column_config={
                "date": st.column_config.DateColumn("date", format="YYYY-MM-DD"),
                "base": st.column_config.TextColumn("base"),
                "quote": st.column_config.TextColumn("quote"),
                "type": st.column_config.TextColumn("type"),
                "value": st.column_config.NumberColumn("value (IDR)", format="%.4f"),
            },
        )
        export_df = display_raw
        export_name = "bi_kurs_asli_terfilter.csv"

    st.caption(
        f"Menampilkan **{min(len(export_df), max_rows_show):,}** dari **{len(export_df):,}** baris hasil filter/pencarian."
    )

    st.download_button(
        label="⬇️ Unduh Data Terfilter (.csv)",
        data=export_df.to_csv(index=False).encode("utf-8"),
        file_name=export_name,
        mime="text/csv",
        type="primary",
    )


# ------------------------------------------------------------------------------
# TAB 3: STATISTIK DESKRIPTIF & KUALITAS DATA
# ------------------------------------------------------------------------------
with tab3:
    render_html('<div class="section-pill">✅ Audit Kualitas Dataset Penuh (bi.csv)</div>')

    missing_total = int(raw_df.isna().sum().sum())
    dup_total = int(raw_df.duplicated(subset=["date", "base", "quote", "type"]).sum())
    non_pos = int((raw_df["value"] <= 0).sum())
    unpaired = int(pivot_df[["buy", "sell"]].isna().sum().sum())

    q1, q2, q3, q4 = st.columns(4)
    with q1:
        bg = "linear-gradient(135deg,#059669,#10B981)" if missing_total == 0 else "linear-gradient(135deg,#DC2626,#F97316)"
        render_html(f'<div class="quality-badge" style="background:{bg};">Missing Values<br><span style="font-size:1.5rem;">{missing_total}</span></div>')
    with q2:
        bg = "linear-gradient(135deg,#0284C7,#06B6D4)" if dup_total == 0 else "linear-gradient(135deg,#DC2626,#F97316)"
        render_html(f'<div class="quality-badge" style="background:{bg};">Baris Duplikat<br><span style="font-size:1.5rem;">{dup_total}</span></div>')
    with q3:
        bg = "linear-gradient(135deg,#7C3AED,#A855F7)" if non_pos == 0 else "linear-gradient(135deg,#DC2626,#F97316)"
        render_html(f'<div class="quality-badge" style="background:{bg};">Nilai ≤ 0<br><span style="font-size:1.5rem;">{non_pos}</span></div>')
    with q4:
        bg = "linear-gradient(135deg,#EA580C,#F59E0B)" if unpaired == 0 else "linear-gradient(135deg,#DC2626,#F97316)"
        render_html(f'<div class="quality-badge" style="background:{bg};">Buy/Sell Hilang<br><span style="font-size:1.5rem;">{unpaired}</span></div>')

    render_html('<div class="section-pill">📊 Ringkasan Statistik Kurs Tengah (Mid) per Mata Uang</div>')

    stats_list = []
    for code, grp in filtered_pivot.sort_values("date").groupby("base"):
        first_mid = grp["mid"].iloc[0]
        last_mid = grp["mid"].iloc[-1]
        pct_change = ((last_mid - first_mid) / first_mid) * 100.0 if first_mid > 0 else np.nan
        stats_list.append(
            {
                "Kode": code,
                "Nama Mata Uang": CURRENCY_NAMES.get(code, code),
                "Observasi": int(len(grp)),
                "Mulai": grp["date"].min().date(),
                "Akhir": grp["date"].max().date(),
                "Min (IDR)": float(grp["mid"].min()),
                "Rata-rata (IDR)": float(grp["mid"].mean()),
                "Median (IDR)": float(grp["mid"].median()),
                "Max (IDR)": float(grp["mid"].max()),
                "Std Dev": float(grp["mid"].std()),
                "Spread Rata-rata (%)": float(grp["spread_pct"].mean()),
                "Perubahan (%)": float(pct_change),
            }
        )
    stats_df = pd.DataFrame(stats_list)

    st.dataframe(
        stats_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Mulai": st.column_config.DateColumn("Mulai", format="YYYY-MM-DD"),
            "Akhir": st.column_config.DateColumn("Akhir", format="YYYY-MM-DD"),
            "Min (IDR)": st.column_config.NumberColumn(format="%.4f"),
            "Rata-rata (IDR)": st.column_config.NumberColumn(format="%.4f"),
            "Median (IDR)": st.column_config.NumberColumn(format="%.4f"),
            "Max (IDR)": st.column_config.NumberColumn(format="%.4f"),
            "Std Dev": st.column_config.NumberColumn(format="%.4f"),
            "Spread Rata-rata (%)": st.column_config.ProgressColumn(
                "Spread Rata-rata (%)",
                format="%.2f%%",
                min_value=0.0,
                max_value=safe_max_spread(stats_df["Spread Rata-rata (%)"]),
            ),
            "Perubahan (%)": st.column_config.NumberColumn(format="%.2f%%"),
        },
    )

    st.download_button(
        label="⬇️ Unduh Tabel Statistik (.csv)",
        data=stats_df.to_csv(index=False).encode("utf-8"),
        file_name="bi_statistik_mata_uang.csv",
        mime="text/csv",
    )

    # Deteksi otomatis mata uang yang mulai tercatat setelah tanggal paling awal
    late_starters = (
        pivot_df.groupby("base")["date"]
        .min()
        .loc[lambda s: s.dt.date > min_date]
        .sort_values()
    )
    if not late_starters.empty:
        notes = ", ".join(
            [f"**{code}** (`{dt.strftime('%Y-%m-%d')}`)" for code, dt in late_starters.items()]
        )
        st.info(
            f"📌 **Catatan Cakupan Tanggal:** Tanggal awal dataset adalah `{min_date}`. "
            f"Mata uang yang mulai tercatat setelahnya: {notes}."
        )


# ------------------------------------------------------------------------------
# TAB 4: KAMUS DATA & STRUKTUR KOLOM
# ------------------------------------------------------------------------------
with tab4:
    render_html('<div class="section-pill">📖 Kamus Kolom Dataset (bi.csv)</div>')

    col_cards = [
        ("date", "Tanggal pencatatan kurs transaksi Bank Indonesia (format YYYY-MM-DD).", "linear-gradient(135deg,#2563EB,#38BDF8)"),
        ("base", "Kode ISO 3 huruf mata uang asing yang dikonversi (25 mata uang, mis. USD, EUR, JPY).", "linear-gradient(135deg,#7C3AED,#C084FC)"),
        ("quote", "Mata uang acuan/konversi tujuan. Seluruh baris bernilai IDR (Rupiah Indonesia).", "linear-gradient(135deg,#059669,#34D399)"),
        ("type", "Jenis kuotasi kurs: 'buy' (kurs beli BI) dan 'sell' (kurs jual BI).", "linear-gradient(135deg,#EA580C,#FBBF24)"),
        ("value", "Besaran nilai tukar 1 unit mata uang asing (base) ke dalam Rupiah (IDR).", "linear-gradient(135deg,#E11D48,#FB7185)"),
    ]

    dc = st.columns(2)
    for idx, (col_name, col_desc, gradient) in enumerate(col_cards):
        with dc[idx % 2]:
            render_html(
                f"""
                <div class="dict-card" style="background:{gradient};">
                    <div class="dict-title">🔹 {col_name}</div>
                    <p class="dict-desc">{col_desc}</p>
                </div>
                """
            )

    render_html('<div class="section-pill">🌐 Daftar Lengkap 25 Mata Uang dalam Dataset</div>')
    meta_rows = []
    for code, grp in pivot_df.groupby("base"):
        meta_rows.append(
            {
                "Kode": code,
                "Nama Mata Uang": CURRENCY_NAMES.get(code, code),
                "Tanggal Awal": grp["date"].min().strftime("%Y-%m-%d"),
                "Tanggal Akhir": grp["date"].max().strftime("%Y-%m-%d"),
                "Jumlah Hari": int(len(grp)),
                "Kurs Tengah Terakhir": round(float(grp.sort_values("date")["mid"].iloc[-1]), 4),
            }
        )
    st.dataframe(pd.DataFrame(meta_rows), use_container_width=True, hide_index=True)

    with st.expander("🔍 Lihat Tipe Data & Contoh Baris Awal / Akhir (Raw CSV)"):
        st.write("**Tipe Data Kolom (`raw_df.dtypes`)**")
        dtype_df = pd.DataFrame(
            {"Kolom": raw_df.columns, "Tipe Data": [str(t) for t in raw_df.dtypes]}
        )
        st.dataframe(dtype_df, use_container_width=True, hide_index=True)

        p1, p2 = st.columns(2)
        with p1:
            st.write("**5 Baris Pertama (`head`)**")
            st.dataframe(raw_df.head(5), use_container_width=True, hide_index=True)
        with p2:
            st.write("**5 Baris Terakhir (`tail`)**")
            st.dataframe(raw_df.tail(5), use_container_width=True, hide_index=True)

render_html(
    """
    <div class="footer-note">
        Halaman <strong>Page 2 — Data Kurs Transaksi BI (IDR)</strong> • Dibangun dengan Streamlit &amp; Altair
    </div>
    """
)