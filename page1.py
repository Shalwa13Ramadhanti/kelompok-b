#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:35
# Distributed under terms of the MIT license.

"""
Page 1 - Home / Beranda (Materi Lengkap)
Proyek Kelompok B | BI Rate Indonesia (ELA6105)
"""

import streamlit as st

try:
    st.set_page_config(
        page_title="Proyek Kelompok B | BI Rate Indonesia",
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
# CUSTOM CSS (COLOR PALETTE PASTEL)
# ==============================================================================
render_html(
    """
    <style>
        .stApp {
            background-color: #FFFFFF;
            color: #2D3748;
        }
        [data-testid="stSidebar"] {
            background-color: #F4F5FA;
            border-right: 1px solid #E5E9F2;
        }
        .sidebar-panel {
            background: linear-gradient(135deg, #ECE8F8 0%, #F4F5FA 100%);
            border: 1px solid #E2DEF0;
            border-radius: 14px;
            padding: 14px 16px;
            margin-top: 10px;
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
        .page-title {
            font-size: 2.2rem;
            font-weight: 800;
            color: #2D3748;
            margin: 0 0 0.15rem 0;
        }
        .page-subtitle {
            font-size: 0.98rem;
            color: #5A6577;
            margin: 0 0 1.3rem 0;
        }
        .hero-card {
            position: relative;
            background: linear-gradient(120deg, #E8E2F4 0%, #EDF2F8 50%, #E1F2EA 100%);
            border-radius: 22px;
            padding: 2.4rem 2.6rem;
            box-shadow: 0 10px 28px rgba(45, 55, 72, 0.05);
            border: 1px solid #E6EBF2;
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
            color: #4B5563;
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.07em;
            text-transform: uppercase;
            padding: 0.38rem 0.95rem;
            border-radius: 999px;
            margin-bottom: 0.95rem;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
        }
        .hero-content h1 {
            font-size: 2.8rem;
            font-weight: 800;
            line-height: 1.12;
            color: #1A202C;
            margin: 0 0 0.85rem 0;
        }
        .hero-content p {
            font-size: 1rem;
            line-height: 1.65;
            color: #4A5568;
            margin: 0;
        }
        .floating {
            background: rgba(255, 255, 255, 0.92);
            border-radius: 18px;
            padding: 1.3rem 1.8rem;
            min-width: 220px;
            text-align: center;
            box-shadow: 0 8px 22px rgba(45, 55, 72, 0.06);
            border: 1px solid #E6EBF2;
        }
        .floating span {
            display: block;
            font-size: 0.74rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: #6B7FD7;
            margin-bottom: 0.3rem;
        }
        .floating strong {
            display: block;
            font-size: 1.8rem;
            font-weight: 800;
            color: #1A202C;
        }
        .section-title {
            display: inline-block;
            background: #EEF1F7;
            color: #2D3748;
            border-left: 5px solid #6B7FD7;
            padding: 0.48rem 1.1rem;
            border-radius: 10px;
            font-size: 1.1rem;
            font-weight: 800;
            margin: 1.4rem 0 0.9rem 0;
        }
        .info-card {
            background: #F8FAFC;
            border-radius: 16px;
            padding: 1.3rem 1.45rem;
            box-shadow: 0 2px 10px rgba(45, 55, 72, 0.03);
            border: 1px solid #E5E9F2;
            height: 100%;
            margin-bottom: 0.85rem;
        }
        .card-blue   { background-color: #DCE8F7; border-color: rgba(255, 255, 255, 0.7); }
        .card-purple { background-color: #EAE0F5; border-color: rgba(255, 255, 255, 0.7); }
        .card-green  { background-color: #DDF2E8; border-color: rgba(255, 255, 255, 0.7); }
        .card-peach  { background-color: #F9E6DC; border-color: rgba(255, 255, 255, 0.7); }
        .info-card h3 {
            font-size: 1.02rem;
            font-weight: 700;
            color: #1A202C;
            margin: 0 0 0.45rem 0;
        }
        .info-card p, .info-card ul {
            font-size: 0.91rem;
            color: #4A5568;
            line-height: 1.62;
            margin: 0;
        }
        .info-card ul {
            padding-left: 1.2rem;
            margin-top: 0.35rem;
        }
        .highlight-box {
            border-radius: 18px;
            padding: 1.4rem 1.6rem;
            border: 1px solid rgba(255, 255, 255, 0.8);
            box-shadow: 0 4px 14px rgba(45, 55, 72, 0.04);
            height: 100%;
            margin-bottom: 0.85rem;
        }
        .highlight-box h4 {
            font-size: 1.08rem;
            font-weight: 800;
            margin: 0 0 0.65rem 0;
            color: #1A202C;
        }
        .highlight-box ul {
            margin: 0;
            padding-left: 1.2rem;
            font-size: 0.91rem;
            line-height: 1.65;
            color: #374151;
        }
        .bg-up { background: #F9E6DC; }
        .bg-down { background: #DDF2E8; }
        .bg-hold { background: #DCE8F7; }
        .step-card {
            background: #FFFFFF;
            border-radius: 16px;
            padding: 1.15rem 1.2rem;
            border: 1px solid #E5E9F2;
            border-top: 5px solid #9FAEEB;
            box-shadow: 0 4px 12px rgba(45, 55, 72, 0.03);
            text-align: center;
            height: 100%;
            margin-bottom: 0.85rem;
        }
        .step-blue   { border-top-color: #9BBCE6; }
        .step-purple { border-top-color: #C2A8E3; }
        .step-green  { border-top-color: #93D3B5; }
        .step-peach  { border-top-color: #F0BFA6; }
        .step-num {
            display: inline-block;
            background: #EEF1F7;
            color: #374151;
            font-weight: 700;
            font-size: 0.78rem;
            padding: 0.25rem 0.75rem;
            border-radius: 999px;
            margin-bottom: 0.55rem;
        }
        .step-card h4 {
            font-size: 0.98rem;
            font-weight: 700;
            color: #1A202C;
            margin: 0 0 0.35rem 0;
        }
        .step-card p {
            font-size: 0.85rem;
            color: #5A6577;
            line-height: 1.5;
            margin: 0;
        }
        .glossary-card {
            background: #F4F5FA;
            border-left: 4px solid #9FAEEB;
            border-radius: 12px;
            padding: 0.95rem 1.1rem;
            margin-bottom: 0.75rem;
            height: 100%;
        }
        .glossary-card strong {
            display: block;
            color: #1A202C;
            font-size: 0.95rem;
            margin-bottom: 0.25rem;
        }
        .glossary-card span {
            font-size: 0.86rem;
            color: #4A5568;
            line-height: 1.5;
        }
        .footer-note {
            text-align: center;
            font-size: 0.84rem;
            color: #5A6577;
            padding: 1.6rem 0 0.5rem 0;
        }
    </style>
    """
)

# ==============================================================================
# PANEL KONTROL SIDEBAR
# ==============================================================================
with st.sidebar:
    render_html(
        """
        <div class="sidebar-panel">
            <div class="sidebar-panel-label">PANEL KONTROL • PAGE 1</div>
            <div class="sidebar-panel-title">📋 Beranda BI Rate</div>
            <p class="sidebar-panel-desc">Landasan teori, transmisi moneter, sejarah, dan dampak BI-Rate.</p>
        </div>
        """
    )

# ==============================================================================
# 1. HEADER & HERO SECTION
# ==============================================================================
render_html(
    """
    <div class="page-title">Proyek Kelompok B</div>
    <div class="page-subtitle">Aplikasi Streamlit Kelompok B • Ekonomi Moneter (ELA6105)</div>
    """
)

render_html(
    """
    <div class="hero-card">
        <div class="hero-content">
            <div class="badge">PAGE 1 • MONETARY ECONOMICS DASHBOARD</div>
            <h1>BI Rate<br>Indonesia.</h1>
            <p>
                Memahami pergerakan suku bunga acuan Bank Indonesia, kerangka kebijakan moneter,
                mekanisme transmisi, hingga dampaknya terhadap inflasi, perbankan, nilai tukar Rupiah,
                dan pertumbuhan ekonomi nasional.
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
# 2. PENGERTIAN & TUJUAN UTAMA BI-RATE
# ==============================================================================
render_html('<div class="section-title">1. Apa Itu BI-Rate?</div>')

render_html(
    """
    <div class="info-card">
        <p>
            <strong>BI-Rate</strong> adalah suku bunga kebijakan (<em>policy rate</em>) yang mencerminkan
            sikap atau <em>stance</em> kebijakan moneter yang ditetapkan oleh <strong>Bank Indonesia (BI)</strong>
            dan diumumkan secara berkala kepada publik melalui <strong>Rapat Dewan Gubernur (RDG)</strong> setiap bulan.
            Suku bunga ini berfungsi sebagai acuan utama bagi perbankan nasional dalam menentukan suku bunga simpanan
            (deposito/tabungan) maupun suku bunga pinjaman (kredit rumah, kendaraan, dan modal usaha).
        </p>
    </div>
    """
)

c1, c2, c3 = st.columns(3)
with c1:
    render_html(
        """
        <div class="info-card card-blue">
            <h3>🎯 Menjaga Stabilitas Harga</h3>
            <p>Mengendalikan laju <strong>inflasi</strong> agar tetap berada dalam rentang sasaran pemerintah dan Bank Indonesia sehingga daya beli masyarakat tetap terjaga.</p>
        </div>
        """
    )
with c2:
    render_html(
        """
        <div class="info-card card-purple">
            <h3>💱 Menjaga Stabilitas Rupiah</h3>
            <p>Menjaga daya tarik aset keuangan domestik agar nilai tukar <strong>Rupiah (IDR)</strong> tetap stabil terhadap mata uang asing di tengah gejolak ekonomi global.</p>
        </div>
        """
    )
with c3:
    render_html(
        """
        <div class="info-card card-green">
            <h3>🚀 Mendorong Pertumbuhan Ekonomi</h3>
            <p>Menyeimbangkan kestabilan makroekonomi dengan ruang pertumbuhan kredit, konsumsi rumah tangga, dan investasi sektor riil secara berkelanjutan.</p>
        </div>
        """
    )

# ==============================================================================
# 3. MEKANISME TRANSMISI KEBIJAKAN MONETER
# ==============================================================================
render_html('<div class="section-title">2. Mekanisme Transmisi Kebijakan Moneter</div>')
st.caption("Bagaimana perubahan BI-Rate pada akhirnya memengaruhi harga barang di pasar dan pertumbuhan ekonomi?")

s1, s2, s3, s4 = st.columns(4)
with s1:
    render_html(
        """
        <div class="step-card step-blue">
            <div class="step-num">Tahap 1</div>
            <h4>Keputusan RDG BI</h4>
            <p>BI menaikkan, menahan, atau menurunkan BI-Rate sesuai kondisi inflasi, kurs, dan ekonomi global.</p>
        </div>
        """
    )
with s2:
    render_html(
        """
        <div class="step-card step-purple">
            <div class="step-num">Tahap 2</div>
            <h4>Pasar Uang & Bank</h4>
            <p>Suku bunga pasar uang antarbank (PUAB), deposito, dan bunga kredit perbankan ikut menyesuaikan.</p>
        </div>
        """
    )
with s3:
    render_html(
        """
        <div class="step-card step-green">
            <div class="step-num">Tahap 3</div>
            <h4>Konsumsi & Investasi</h4>
            <p>Masyarakat dan pelaku usaha menyesuaikan keputusan menabung, meminjam, berbelanja, dan berinvestasi.</p>
        </div>
        """
    )
with s4:
    render_html(
        """
        <div class="step-card step-peach">
            <div class="step-num">Tahap 4</div>
            <h4>Inflasi & Kurs Rupiah</h4>
            <p>Permintaan agregat dan arus modal bergerak, membentuk keseimbangan baru pada inflasi dan nilai tukar.</p>
        </div>
        """
    )

# ==============================================================================
# 4. TIGA ARAH KEBIJAKAN: NAIK, TAHAN, TURUN
# ==============================================================================
render_html('<div class="section-title">3. Dampak Kenaikan, Penahanan, vs Penurunan BI-Rate</div>')

d1, d2, d3 = st.columns(3)
with d1:
    render_html(
        """
        <div class="highlight-box bg-up">
            <h4>🔺 BI-Rate Naik (Hawkish)</h4>
            <ul>
                <li><strong>Bunga tabungan & deposito naik:</strong> masyarakat lebih terdorong menabung.</li>
                <li><strong>Bunga kredit naik:</strong> biaya cicilan dan pinjaman usaha lebih mahal.</li>
                <li><strong>Inflasi terkendali:</strong> konsumsi melambat sehingga tekanan harga mereda.</li>
                <li><strong>Rupiah cenderung menguat:</strong> aset domestik lebih menarik bagi investor asing.</li>
            </ul>
        </div>
        """
    )
with d2:
    render_html(
        """
        <div class="highlight-box bg-hold">
            <h4>➖ BI-Rate Ditahan (Netral)</h4>
            <ul>
                <li><strong>Stabilitas terjaga:</strong> ekonomi dinilai berada di jalur keseimbangan.</li>
                <li><strong>Menunggu data lanjutan:</strong> BI memantau inflasi domestik dan suku bunga global (The Fed).</li>
                <li><strong>Kepastian bisnis:</strong> pelaku usaha dapat merencanakan investasi tanpa lonjakan biaya mendadak.</li>
            </ul>
        </div>
        """
    )
with d3:
    render_html(
        """
        <div class="highlight-box bg-down">
            <h4>🔻 BI-Rate Turun (Dovish)</h4>
            <ul>
                <li><strong>Bunga kredit lebih murah:</strong> mendorong KPR, kredit kendaraan, dan ekspansi usaha.</li>
                <li><strong>Konsumsi & investasi naik:</strong> perputaran uang dan pertumbuhan ekonomi lebih cepat.</li>
                <li><strong>Bunga simpanan turun:</strong> insentif menabung berkurang dibanding investasi riil.</li>
                <li><strong>Waspada kurs & inflasi:</strong> jika terlalu longgar, harga barang bisa naik cepat.</li>
            </ul>
        </div>
        """
    )

# ==============================================================================
# 5. FAKTOR YANG MEMENGARUHI KEPUTUSAN RDG BI
# ==============================================================================
render_html('<div class="section-title">4. Faktor Penentu Keputusan BI-Rate</div>')

f1, f2 = st.columns(2)
with f1:
    render_html(
        """
        <div class="info-card card-blue">
            <h3>🏠 Faktor Domestik (Dalam Negeri)</h3>
            <ul>
                <li><strong>Ekspektasi Inflasi:</strong> termasuk inflasi inti, pangan bergejolak (<em>volatile food</em>), dan harga yang diatur pemerintah (<em>administered prices</em>).</li>
                <li><strong>Pertumbuhan Ekonomi:</strong> laju PDB, daya beli masyarakat, dan tingkat pengangguran.</li>
                <li><strong>Kredit & Likuiditas Perbankan:</strong> pertumbuhan penyaluran kredit ke sektor produktif.</li>
                <li><strong>Stabilitas Nilai Tukar Rupiah:</strong> tekanan permintaan valas untuk impor dan pembayaran utang luar negeri.</li>
            </ul>
        </div>
        """
    )
with f2:
    render_html(
        """
        <div class="info-card card-purple">
            <h3>🌍 Faktor Global (Luar Negeri)</h3>
            <ul>
                <li><strong>Suku Bunga The Fed (AS):</strong> selisih bunga Indonesia vs AS menentukan arus modal asing (<em>capital inflow/outflow</em>).</li>
                <li><strong>Harga Komoditas Dunia:</strong> perubahan harga minyak mentah, batu bara, dan pangan global.</li>
                <li><strong>Ketegangan Geopolitik:</strong> konflik internasional yang mengganggu rantai pasok dan memicu risiko.</li>
                <li><strong>Pertumbuhan Ekonomi Mitra Dagang:</strong> kondisi ekonomi AS, Tiongkok, dan kawasan Eropa.</li>
            </ul>
        </div>
        """
    )

# ==============================================================================
# 6. DAMPAK BI-RATE PADA KEHIDUPAN SEHARI-HARI
# ==============================================================================
render_html('<div class="section-title">5. Dampak BI-Rate di Kehidupan Sehari-hari</div>')

l1, l2, l3, l4 = st.columns(4)
with l1:
    render_html(
        """
        <div class="info-card card-blue">
            <h3>👨‍👩‍👧 Rumah Tangga</h3>
            <p>Memengaruhi besaran cicilan <strong>KPR</strong>, kredit kendaraan, bunga kartu kredit, hingga imbal hasil tabungan dan deposito.</p>
        </div>
        """
    )
with l2:
    render_html(
        """
        <div class="info-card card-purple">
            <h3>🏢 Pelaku Usaha & UMKM</h3>
            <p>Menentukan biaya pinjaman modal kerja, keputusan ekspansi pabrik, serta kemampuan merekrut tenaga kerja baru.</p>
        </div>
        """
    )
with l3:
    render_html(
        """
        <div class="info-card card-green">
            <h3>🏦 Perbankan</h3>
            <p>Mengatur margin bunga bersih (<em>Net Interest Margin</em>), likuiditas antarbank, dan risiko kredit macet (NPL).</p>
        </div>
        """
    )
with l4:
    render_html(
        """
        <div class="info-card card-peach">
            <h3>📈 Investor & Pasar Modal</h3>
            <p>Memengaruhi harga obligasi/SBN, daya tarik saham sektor properti & perbankan, serta nilai tukar valas.</p>
        </div>
        """
    )

# ==============================================================================
# 7. EVOLUSI NAMA & KERANGKA SUKU BUNGA ACUAN BI
# ==============================================================================
render_html('<div class="section-title">6. Evolusi Nama & Kerangka Suku Bunga Acuan BI</div>')

t1, t2, t3 = st.columns(3)
with t1:
    render_html(
        """
        <div class="info-card card-blue">
            <h3>📌 Era BI Rate (2005 – 2016)</h3>
            <p>Suku bunga kebijakan utama yang berorientasi pada instrumen bertenor 12 bulan untuk memberi sinyal kebijakan moneter kepada pasar.</p>
        </div>
        """
    )
with t2:
    render_html(
        """
        <div class="info-card card-purple">
            <h3>🔄 Era BI-7DRR (2016 – 2023)</h3>
            <p>Mulai berlaku 19 Agustus 2016. Tenor dipersingkat menjadi 7 hari (<em>BI 7-Day Reverse Repo Rate</em>) agar transmisi ke pasar uang dan perbankan jauh lebih cepat.</p>
        </div>
        """
    )
with t3:
    render_html(
        """
        <div class="info-card card-peach">
            <h3>✨ Era BI-Rate (Akhir 2023 – Sekarang)</h3>
            <p>Sejak 21 Desember 2023, penamaan resmi disederhanakan kembali menjadi <strong>BI-Rate</strong> agar lebih mudah dipahami publik, tanpa mengubah substansi tenor 7 hari.</p>
        </div>
        """
    )

# ==============================================================================
# 8. GLOSARIUM / ISTILAH PENTING
# ==============================================================================
render_html('<div class="section-title">7. Glosarium Istilah Penting</div>')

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
# 9. FAQ & PANDUAN NAVIGASI WEBSITE
# ==============================================================================
render_html('<div class="section-title">8. Pertanyaan Umum (FAQ) & Panduan Navigasi</div>')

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
        <strong>Proyek Kelompok B</strong> • Dashboard Ekonomi Moneter & Kurs Bank Indonesia • Dibangun dengan Streamlit
    </div>
    """
)