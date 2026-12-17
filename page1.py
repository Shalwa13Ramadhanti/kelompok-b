def page_home():
    # ==========================================
    # A. HERO BANNER 3D
    # ==========================================
    st.markdown("""
    <div class="hero-3d">
        <span class="hero-badge">⚡ 3D Monetary & FX Intelligence</span>
        <h1 class="hero-title">Dashboard Kurs Transaksi Bank Indonesia</h1>
        <p class="hero-subtitle">Ringkasan data aktual <b>bi.csv</b> (2016–2026), simulasi konversi nilai tukar, perbandingan antar-mata uang, dan konteks stabilitas kebijakan moneter.</p>
    </div>
    """, unsafe_allow_html=True)

    # ==========================================
    # B. KONTROL MATA UANG & TANGGAL ACUAN
    # ==========================================
    col_sel1, col_sel2 = st.columns([1.4, 1])
    with col_sel1:
        selected_curr = st.selectbox(
            "Pilih Mata Uang Utama (Base / IDR):",
            currencies,
            index=default_curr_idx,
            key="home_main_curr"
        )
    with col_sel2:
        sub_all = df[df["base"] == selected_curr].sort_values("date_dt").reset_index(drop=True)
        avail_dates = sub_all["date"].tolist()
        ref_date = st.selectbox(
            "Pilih Tanggal Snapshot Acuan:",
            options=avail_dates,
            index=len(avail_dates) - 1,
            key="home_ref_date"
        )

    idx_curr = sub_all.index[sub_all["date"] == ref_date][0]
    latest = sub_all.loc[idx_curr]
    prev = sub_all.loc[idx_curr - 1] if idx_curr > 0 else latest
    first_row = sub_all.iloc[0]

    diff_mid = latest["mid"] - prev["mid"]
    pct_mid = (diff_mid / prev["mid"] * 100.0) if prev["mid"] else 0.0
    delta_label = f"{diff_mid:+,.2f} IDR ({pct_mid:+.2f}%)"
    delta_class = "delta-up" if diff_mid > 0 else ("delta-down" if diff_mid < 0 else "delta-stable")

    cum_change_pct = ((latest["mid"] - first_row["mid"]) / first_row["mid"] * 100.0) if first_row["mid"] else 0.0

    # ==========================================
    # C. 4 KARTU METRIK 3D UTAMA
    # ==========================================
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

    # ==========================================
    # D. KALKULATOR KONVERSI KURS INTERAKTIF + RINGKASAN STATISTIK AKTUAL
    # ==========================================
    col_conv, col_stat = st.columns([1.15, 1])

    with col_conv:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader(f"🧮 Kalkulator Simulasi Kurs ({latest['date']})")
        arah = st.radio(
            "Arah Transaksi:",
            [f"{selected_curr} → IDR (Nasabah Menjual Valas / Bank Membeli [Buy])",
             f"IDR → {selected_curr} (Nasabah Membeli Valas / Bank Menjual [Sell])"],
            horizontal=False,
            key="home_calc_dir"
        )
        if arah.startswith(f"{selected_curr} → IDR"):
            nominal_valas = st.number_input(f"Masukkan Nominal {selected_curr}:", min_value=0.0, value=100.0, step=50.0)
            hasil_idr = nominal_valas * latest["buy"]
            st.markdown(f"""
            <div style="margin-top:0.8rem; padding:1rem; border-radius:14px; background:rgba(0,245,160,0.12); border:1px solid rgba(0,245,160,0.35);">
                <div style="font-size:0.85rem; color:#a5f3fc;">Estimasi Penerimaan (menggunakan kurs <b>Buy {latest['buy']:,.2f}</b>):</div>
                <div style="font-size:1.7rem; font-weight:800; color:#00f5a0;">Rp {hasil_idr:,.2f}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            nominal_idr = st.number_input("Masukkan Nominal Rupiah (IDR):", min_value=0.0, value=10_000_000.0, step=500_000.0)
            hasil_valas = (nominal_idr / latest["sell"]) if latest["sell"] > 0 else 0.0
            st.markdown(f"""
            <div style="margin-top:0.8rem; padding:1rem; border-radius:14px; background:rgba(0,217,245,0.12); border:1px solid rgba(0,217,245,0.35);">
                <div style="font-size:0.85rem; color:#a5f3fc;">Estimasi Perolehan {selected_curr} (menggunakan kurs <b>Sell {latest['sell']:,.2f}</b>):</div>
                <div style="font-size:1.7rem; font-weight:800; color:#7dd3fc;">{hasil_valas:,.4f} {selected_curr}</div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_stat:
        min_val = sub_all["mid"].min()
        max_val = sub_all["mid"].max()
        mean_val = sub_all["mid"].mean()
        med_val = sub_all["mid"].median()
        std_val = sub_all["mid"].std()

        valid_ret = sub_all.dropna(subset=["daily_return_pct"])
        max_jump_row = valid_ret.loc[valid_ret["daily_return_pct"].idxmax()] if not valid_ret.empty else None
        max_drop_row = valid_ret.loc[valid_ret["daily_return_pct"].idxmin()] if not valid_ret.empty else None

        jump_txt = f"{max_jump_row['daily_return_pct']:+.2f}% ({max_jump_row['date']})" if max_jump_row is not None else "-"
        drop_txt = f"{max_drop_row['daily_return_pct']:+.2f}% ({max_drop_row['date']})" if max_drop_row is not None else "-"

        st.markdown(f"""
        <div class="glass-panel" style="height: 100%;">
            <h3>📌 Profil Statistik Historis {selected_curr}/IDR</h3>
            <p style="color:#94a3b8; font-size:0.85rem; margin-top:-6px;">Periode {sub_all['date'].min()} s.d. {sub_all['date'].max()} ({len(sub_all):,} hari observasi)</p>
            <ul style="color:#e2e8f0; line-height:1.75; padding-left:1.1rem; margin-bottom:0.5rem;">
                <li><b>Rata-rata & Median Mid:</b> {mean_val:,.2f} IDR (Median: {med_val:,.2f} IDR)</li>
                <li><b>Rentang Min – Maks:</b> {min_val:,.2f} – {max_val:,.2f} IDR</li>
                <li><b>Standar Deviasi Mid:</b> {std_val:,.2f} IDR</li>
                <li><b>Lonjakan Harian Terbesar:</b> <span style="color:#fda4af;">{jump_txt}</span></li>
                <li><b>Penurunan Harian Terdalam:</b> <span style="color:#7dd3fc;">{drop_txt}</span></li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    # ==========================================
    # E. GAUGE POSISI KURS + TREN MINI & INSIGHT OTOMATIS
    # ==========================================
    col_gauge, col_mini = st.columns([1.1, 1.15])

    with col_gauge:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader(f"🧭 Gauge Posisi {selected_curr}/IDR Terhadap Rentang 2016–2026")
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=float(latest["mid"]),
            delta={"reference": float(mean_val), "valueformat": ",.2f", "increasing": {"color": "#fb7185"}, "decreasing": {"color": "#00f5a0"}},
            number={"valueformat": ",.2f", "font": {"color": "#ffffff", "size": 36}},
            title={"text": f"Acuan vs Rata-rata Historis ({mean_val:,.2f})", "font": {"color": "#cbd5e1", "size": 14}},
            gauge={
                "axis": {"range": [float(min_val), float(max_val)], "tickcolor": "#ffffff"},
                "bar": {"color": "#00f5a0", "thickness": 0.35},
                "bgcolor": "rgba(255,255,255,0.08)",
                "borderwidth": 1,
                "bordercolor": "rgba(255,255,255,0.25)",
                "steps": [
                    {"range": [float(min_val), float(min_val + (max_val - min_val) / 3)], "color": "rgba(56, 189, 248, 0.35)"},
                    {"range": [float(min_val + (max_val - min_val) / 3), float(min_val + 2 * (max_val - min_val) / 3)], "color": "rgba(0, 245, 160, 0.35)"},
                    {"range": [float(min_val + 2 * (max_val - min_val) / 3), float(max_val)], "color": "rgba(251, 113, 133, 0.35)"}
                ],
                "threshold": {"line": {"color": "#ffffff", "width": 4}, "thickness": 0.75, "value": float(mean_val)}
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

    with col_mini:
        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.subheader(f"📉 Sparkline Kurs Tengah & Moving Average 30 Hari ({selected_curr}/IDR)")
        sub_plot = sub_all.copy()
        sub_plot["ma30"] = sub_plot["mid"].rolling(30, min_periods=5).mean()

        fig_spark = go.Figure()
        fig_spark.add_trace(go.Scatter(
            x=sub_plot["date_dt"], y=sub_plot["mid"],
            mode="lines", name="Kurs Tengah (Mid)",
            line=dict(color="#00d9f5", width=2)
        ))
        fig_spark.add_trace(go.Scatter(
            x=sub_plot["date_dt"], y=sub_plot["ma30"],
            mode="lines", name="MA-30 Hari",
            line=dict(color="#00f5a0", width=2.5, dash="dot")
        ))
        fig_spark.update_layout(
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
        st.plotly_chart(fig_spark, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ==========================================
    # F. PERBANDINGAN LINTAS MATA UANG PADA TANGGAL TERAKHIR
    # ==========================================
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.subheader(f"🌐 Snapshot Perbandingan Lintas Mata Uang (Tanggal {df['date'].max()})")
    latest_date_str = df["date"].max()
    snap_df = df[df["date"] == latest_date_str][["base", "buy", "sell", "mid", "spread", "spread_pct"]].sort_values("mid", ascending=False).reset_index(drop=True)

    st.dataframe(
        snap_df.style.format({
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
    <p style="color:#cbd5e1; font-size:0.9rem; margin-top:0.9rem; margin-bottom:0;">
        <b>Catatan Konteks Kebijakan Moneter:</b> Data kurs jual-beli harian Bank Indonesia ini mencerminkan dinamika nilai tukar Rupiah terhadap berbagai mata uang mitra dagang dan keuangan global. Dalam kerangka kebijakan moneter, pergerakan nilai tukar yang tajam atau persisten berinteraksi dengan ekspektasi inflasi dan arus modal, sehingga menjadi salah satu indikator yang dicermati otoritas moneter di samping suku bunga acuan.
    </p>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)