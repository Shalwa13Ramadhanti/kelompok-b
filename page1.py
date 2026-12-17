#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:35
# Distributed under terms of the MIT license.

"""

"""

import streamlit as st

try:
    st.set_page_config(
        page_title="Proyek Kelompok 007 | BI Rate Indonesia",
        page_icon="📈",
        layout="wide",
        initial_sidebar_state="expanded",
    )
except Exception:
    pass


def render_html(html: str) -> None:
    """Render HTML tanpa spasi menjorok agar tidak terbaca sebagai blok kode Markdown."""
    cleaned = "\n".join(line.strip() for line in html.splitlines() if line.strip())
    st.markdown(cleaned, unsafe_allow_html=True)


# ==============================================================================
# CUSTOM CSS (TEMA GRADASI PASTEL MODERN & RAPI)
# ==============================================================================
render_html(
    """
    <style>
        .stApp {
            background: linear-gradient(135deg, #EEF6FF 0%, #FDF2F8 50%, #F0FDF4 100%);
        }
        .page-title {
            font-size: 2.3rem;
            font-weight: 800;
            color: #1E293B;
            margin: 0 0 0.15rem 0;
        }
        .page-subtitle {
            font-size: 1rem;
            color: #64748B;
            margin: 0 0 1.4rem 0;
        }
        .hero-card {
            position: relative;
            background: linear-gradient(125deg, #DCEBFF 0%, #F5E1FD 52%, #FFE8D6 100%);
            border-radius: 26px;
            padding: 2.6rem 2.8rem;
            box-shadow: 0 18px 40px rgba(99, 102, 241, 0.12);
            border: 1px solid rgba(255, 255, 255, 0.85);
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 2rem;
            margin-bottom: 1.8rem;
        }
        .hero-content {
            max-width: 650px;
        }
        .badge {
            display: inline-block;
            background: rgba(255, 255, 255, 0.88);
            color: #475569;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            padding: 0.42rem 1rem;
            border-radius: 999px;
            margin-bottom: 1rem;
            box-shadow: 0 4px 12px rgba(15, 23, 42, 0.06);
        }
        .hero-content h1 {
            font-size: 3rem;
            font-weight: 800;
            line-height: 1.12;
            color: #0F172A;
            margin: 0 0 0.9rem 0;
        }
        .hero-content p {
            font-size: 1.03rem;
            line-height: 1.65;
            color: #475569;
            margin: 0;
        }
        .floating {
            background: rgba(255, 255, 255, 0.92);
            border-radius: 20px;
            padding: 1.4rem 2rem;
            min-width: 230px;
            text-align: center;
            box-shadow: 0 14px 30px rgba(79, 70, 229, 0.14);
            border: 1px solid rgba(255, 255, 255, 0.95);
        }
        .floating span {
            display: block;
            font-size: 0.78rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: #6366F1;
            margin-bottom: 0.35rem;
        }
        .floating strong {
            display: block;
            font-size: 1.85rem;
            font-weight: 800;
            color: #0F172A;
        }
        .section-title {
            display: inline-block;
            background: linear-gradient(90deg, #FFFFFF, #EFF6FF);
            color: #0F172A;
            border-left: 5px solid #6366F1;
            padding: 0.5rem 1.1rem;
            border-radius: 10px;
            font-size: 1.15rem;
            font-weight: 800;
            margin: 1.2rem 0 0.9rem 0;
            box-shadow: 0 4px 12px rgba(15, 23, 42, 0.04);
        }
        .info-card {
            background: rgba(255, 255, 255, 0.9);
            border-radius: 18px;
            padding: 1.35rem 1.5rem;
            box-shadow: 0 8px 22px rgba(15, 23, 42, 0.06);
            border: 1px solid rgba(255, 255, 255, 0.95);
            height: 100%;
            margin-bottom: 0.8rem;
        }
        .info-card h3 {
            font-size: 1.05rem;
            font-weight: 700;
            color: #1E293B;
            margin: 0 0 0.45rem 0;
        }
        .info-card p {
            font-size: 0.92rem;
            color: #475569;
            line-height: 1.6;
            margin: 0;
        }
        .highlight-box {
            border-radius: 18px;
            padding: 1.4rem 1.6rem;
            color: #FFFFFF;
            box-shadow: 0 10px 22px rgba(15, 23, 42, 0.12);
            height: 100%;
            margin-bottom: 0.8rem;
        }
        .highlight-box h4 {
            font-size: 1.1rem;
            font-weight: 800;
            margin: 0 0 0.6rem 0;
            color: #FFFFFF;
        }
        .highlight-box ul {
            margin: 0;
            padding-left: 1.2rem;
            font-size: 0.92rem;
            line-height: 1.65;
        }
        .bg-up { background: linear-gradient(135deg, #E11D48, #F97316); }
        .bg-down { background: linear-gradient(135deg, #059669, #0EA5E9); }
        .step-card {
            background: #FFFFFF;
            border-radius: 16px;
            padding: 1.15rem 1.2rem;
            border-top: 5px solid #6366F1;
            box-shadow: 0 8px 20px rgba(15, 23, 42, 0.05);
            text-align: center;
            height: 100%;
            margin-bottom: 0.8rem;
        }
        .step-num {
            display: inline-block;
            background: #EEF2FF;
            color: #4F46E5;
            font-weight: 800;
            font-size: 0.82rem;
            padding: 0.25rem 0.7rem;
            border-radius: 999px;
            margin-bottom: 0.5rem;
        }
        .step-card h4 {
            font-size: 0.98rem;
            font-weight: 700;
            color: #0F172A;
            margin: 0 0 0.35rem 0;
        }
        .step-card p {
            font-size: 0.85rem;
            color: #64748B;
            line-height: 1.5;
            margin: 0;
        }
        .glossary-card {
            background: #FFFFFF;
            border-left: 4px solid #0EA5E9;
            border-radius: 12px;
            padding: 0.95rem 1.1rem;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
            margin-bottom: 0.75rem;
            height: 100%;
        }
        .glossary-card strong {
            display: block;
            color: #0F172A;
            font-size: 0.96rem;
            margin-bottom: 0.25rem;
        }
        .glossary-card span {
            font-size: 0.87rem;
            color: #475569;
            line-height: 1.5;
        }
        .footer-note {
            text-align: center;
            font-size: 0.85rem;
            color: #64748B;
            padding: 1.5rem 0 0.5rem 0;
        }
    </style>
    """
)

# ==============================================================================
# 1. HEADER & HERO SECTION
# ==============================================================================
render_html(
    """
    <div class="page-title">Proyek Kelompok 007</div>
    <div class="page-subtitle">Aplikasi Streamlit Kelompok 007 • Ekonomi Moneter</div>
    """
)

render_html(
    """
    <div class="hero-card">
        <div class="hero-content">
            <div class="badge">✦ MONETARY ECONOMICS DASHBOARD</div>
            <h1>BI Rate<br>Indonesia.</h1>
            <p>
                Memahami pergerakan suku bunga acuan Bank Indonesia, mekanisme kebijakan moneter,
                serta dampaknya terhadap inflasi, perbankan, dan stabilitas nilai tukar Rupiah
                melalui visualisasi data yang interaktif.
            </p>
        </div>
        <div class="floating">
            <span>Economic Indicator</span>
            <strong>BI RATE %</strong>
        </div>
    </div>
    """
)

# ==============================================================================
# 2. PENGERTIAN & TUJUAN BI RATE
# ==============================================================================
render_html('<div class="section-title">1. Apa Itu BI Rate?</div>')

render_html(
    """
    <div class="info-card">
        <p>
            <strong>BI-Rate</strong> adalah suku bunga kebijakan (<em>policy rate</em>) yang mencerminkan
            sikap atau <em>stance</em> kebijakan moneter yang ditetapkan oleh <strong>Bank Indonesia (BI)</strong>
            dan diumumkan secara berkala kepada publik melalui <strong>Rapat Dewan Gubernur (RDG)</strong> setiap bulan.
            Suku bunga ini menjadi acuan utama bagi perbankan nasional dalam menentukan suku bunga simpanan
            (deposito/tabungan) maupun suku bunga pinjaman (kredit rumah, kendaraan, dan modal usaha).
        </p>
    </div>
    """
)

c1, c2, c3 = st.columns(3)
with c1:
    render_html(
        """
        <div class="info-card">
            <h3>🎯 Menjaga Stabilitas Harga</h3>
            <p>Mengendalikan laju <strong>inflasi</strong> agar tetap berada dalam rentang sasaran yang ditetapkan pemerintah bersama Bank Indonesia sehingga daya beli masyarakat terjaga.</p>
        </div>
        """
    )
with c2:
    render_html(
        """
        <div class="info-card">
            <h3>💱 Menjaga Stabilitas Rupiah</h3>
            <p>Menjaga daya tarik aset keuangan domestik agar nilai tukar <strong>Rupiah (IDR)</strong> tetap stabil terhadap mata uang asing di tengah dinamika ekonomi global.</p>
        </div>
        """
    )
with c3:
    render_html(
        """
        <div class="info-card">
            <h3>🚀 Mendorong Pertumbuhan Ekonomi</h3>
            <p>Menyeimbangkan kestabilan makroekonomi dengan ruang pertumbuhan kredit, konsumsi rumah tangga, dan investasi sektor riil secara berkelanjutan.</p>
        </div>
        """
    )

# ==============================================================================
# 3. MEKANISME TRANSMISI KEBIJAKAN MONETER
# ==============================================================================
render_html('<div class="section-title">2. Mekanisme Transmisi Kebijakan Moneter</div>')

st.caption(
    "Bagaimana perubahan BI-Rate pada akhirnya memengaruhi harga barang di pasar dan pertumbuhan ekonomi?"
)

s1, s2, s3, s4 = st.columns(4)
with s1:
    render_html(
        """
        <div class="step-card">
            <div class="step-num">Tahap 1</div>
            <h4>Keputusan RDG BI</h4>
            <p>Bank Indonesia menaikkan, menahan, atau menurunkan BI-Rate sesuai kondisi inflasi dan global.</p>
        </div>
        """
    )
with s2:
    render_html(
        """
        <div class="step-card">
            <div class="step-num">Tahap 2</div>
            <h4>Pasar Uang & Bank</h4>
            <p>Suku bunga pasar uang antarbank (PUAB), deposito, dan bunga kredit perbankan ikut menyesuaikan.</p>
        </div>
        """
    )
with s3:
    render_html(
        """
        <div class="step-card">
            <div class="step-num">Tahap 3</div>
            <h4>Konsumsi & Investasi</h4>
            <p>Masyarakat dan pelaku usaha menyesuaikan keputusan menabung, meminjam, berbelanja, dan berinvestasi.</p>
        </div>
        """
    )
with s4:
    render_html(
        """
        <div class="step-card">
            <div class="step-num">Tahap 4</div>
            <h4>Inflasi & Kurs Rupiah</h4>
            <p>Permintaan agregat dan arus modal bergerak, membentuk keseimbangan baru pada inflasi dan nilai tukar.</p>
        </div>
        """
    )

# ==============================================================================
# 4. DAMPAK KENAIKAN VS PENURUNAN BI RATE
# ==============================================================================
render_html('<div class="section-title">3. Dampak Kenaikan vs Penurunan BI Rate</div>')

d_left, d_right = st.columns(2)
with d_left:
    render_html(
        """
        <div class="highlight-box bg-up">
            <h4>🔺 Ketika BI-Rate Naik (Kebijakan Ketat / Hawkish)</h4>
            <ul>
                <li><strong>Bunga tabungan & deposito naik:</strong> masyarakat lebih terdorong untuk menabung.</li>
                <li><strong>Bunga kredit naik:</strong> biaya cicilan dan pinjaman usaha menjadi lebih mahal.</li>
                <li><strong>Inflasi terkendali:</strong> laju konsumsi melambat sehingga tekanan kenaikan harga mereda.</li>
                <li><strong>Rupiah cenderung menguat:</strong> imbal hasil aset domestik lebih menarik bagi investor.</li>
            </ul>
        </div>
        """
    )
with d_right:
    render_html(
        """
        <div class="highlight-box bg-down">
            <h4>🔻 Ketika BI-Rate Turun (Kebijakan Longgar / Dovish)</h4>
            <ul>
                <li><strong>Bunga kredit lebih murah:</strong> mendorong pengajuan KPR, kredit kendaraan, dan ekspansi bisnis.</li>
                <li><strong>Konsumsi & investasi meningkat:</strong> aktivitas ekonomi dan perputaran uang lebih cepat.</li>
                <li><strong>Bunga simpanan menurun:</strong> insentif menabung berkurang dibanding berinvestasi di sektor riil.</li>
                <li><strong>Perlu kewaspadaan kurs & inflasi:</strong> jika terlalu longgar, harga barang bisa cepat naik.</li>
            </ul>
        </div>
        """
    )

# ==============================================================================
# 5. SEJARAH TRANSFORMASI SUKU BUNGA ACUAN BI
# ==============================================================================
render_html('<div class="section-title">4. Evolusi Nama & Kerangka Suku Bunga Acuan BI</div>')

t1, t2, t3 = st.columns(3)
with t1:
    render_html(
        """
        <div class="info-card">
            <h3>📌 Era BI Rate (2005 – 2016)</h3>
            <p>Digunakan sebagai suku bunga kebijakan utama yang berorientasi pada instrumen bertenor 12 bulan untuk memberi sinyal kebijakan moneter.</p>
        </div>
        """
    )
with t2:
    render_html(
        """
        <div class="info-card">
            <h3>🔄 Era BI 7-Day Reverse Repo Rate (2016 – 2023)</h3>
            <p>Mulai berlaku 19 Agustus 2016. Tenor dipersingkat menjadi 7 hari agar transmisi suku bunga kebijakan ke pasar uang dan perbankan jauh lebih cepat.</p>
        </div>
        """
    )
with t3:
    render_html(
        """
        <div class="info-card">
            <h3>✨ Era BI-Rate (Akhir 2023 – Sekarang)</h3>
            <p>Sejak 21 Desember 2023, penamaan resmi disederhanakan kembali menjadi <strong>BI-Rate</strong> agar lebih ringkas dan mudah dipahami publik, tanpa mengubah substansi tenor 7 hari.</p>
        </div>
        """
    )

# ==============================================================================
# 6. GLOSARIUM / ISTILAH PENTING
# ==============================================================================
render_html('<div class="section-title">5. Istilah Penting yang Perlu Diketahui</div>')

g1, g2, g3 = st.columns(3)
with g1:
    render_html(
        """
        <div class="glossary-card">
            <strong>Inflasi</strong>
            <span>Kenaikan harga barang dan jasa secara umum dan terus-menerus dalam jangka waktu tertentu.</span>
        </div>
        """
    )
    render_html(
        """
        <div class="glossary-card">
            <strong>Spread Kurs</strong>
            <span>Selisih antara kurs jual dan kurs beli suatu mata uang asing terhadap Rupiah.</span>
        </div>
        """
    )
with g2:
    render_html(
        """
        <div class="glossary-card">
            <strong>Hawkish vs Dovish</strong>
            <span><em>Hawkish</em> cenderung menaikkan bunga untuk melawan inflasi; <em>dovish</em> cenderung menurunkan bunga untuk memacu ekonomi.</span>
        </div>
        """
    )
    render_html(
        """
        <div class="glossary-card">
            <strong>RDG BI</strong>
            <span>Rapat Dewan Gubernur Bank Indonesia yang rutin digelar setiap bulan untuk memutuskan arah suku bunga acuan.</span>
        </div>
        """
    )
with g3:
    render_html(
        """
        <div class="glossary-card">
            <strong>Nilai Tukar (Kurs)</strong>
            <span>Harga satu unit mata uang asing yang dinyatakan dalam mata uang domestik (contoh: USD ke IDR).</span>
        </div>
        """
    )
    render_html(
        """
        <div class="glossary-card">
            <strong>Transmisi Moneter</strong>
            <span>Jalur proses bagaimana keputusan suku bunga BI memengaruhi perbankan, investasi, konsumsi, hingga inflasi.</span>
        </div>
        """
    )

# ==============================================================================
# 7. FAQ & PANDUAN NAVIGASI WEBSITE
# ==============================================================================
render_html('<div class="section-title">6. Pertanyaan Umum (FAQ) & Panduan Navigasi</div>')

with st.expander("❓ Mengapa BI-Rate sangat memengaruhi kurs mata uang asing (seperti USD/IDR)?"):
    st.write(
        "Perbedaan suku bunga Indonesia dengan negara lain (seperti suku bunga The Fed di Amerika Serikat) "
        "memengaruhi minat investor global. Ketika BI-Rate kompetitif atau tinggi, investor cenderung "
        "menempatkan dana di instrumen Rupiah sehingga permintaan terhadap Rupiah meningkat."
    )

with st.expander("❓ Apa hubungan antara halaman ini (Page 1) dengan halaman Data (Page 2)?"):
    st.write(
        "Halaman **Page 1** menyajikan landasan teori dan konsep dasar mengenai kebijakan moneter serta BI-Rate. "
        "Sementara itu, **Page 2** memuat eksplorasi langsung terhadap dataset historis **Kurs Transaksi Bank Indonesia** "
        "(kurs beli, jual, tengah, dan *spread*) dalam bentuk grafik dan tabel interaktif."
    )

with st.expander("❓ Bagaimana cara menggunakan dashboard ini?"):
    st.write(
        "Gunakan menu navigasi di **sidebar sebelah kiri** untuk berpindah antarhalaman. Pada halaman **Data**, "
        "Anda dapat memilih mata uang asing, mengatur rentang tanggal, membandingkan tren dalam skala indeks, "
        "dan mengunduh data hasil filter dalam format `.csv`."
    )

render_html(
    """
    <div class="footer-note">
        <strong>Proyek Kelompok 007</strong> • Dashboard Ekonomi Moneter & Kurs Bank Indonesia • Dibangun dengan Streamlit
    </div>
    """
)