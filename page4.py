import html

import streamlit as st

# ==================================================
# DATA KELOMPOK - CUKUP EDIT BAGIAN INI
# ==================================================

NAMA_KELOMPOK = "Kelompok 007"
KODE_MATKUL = "ELA6105"

ANGGOTA = [
    {"nama": "Nama Anggota 1", "nim": "NIM Anggota 1", "bagian": "Page 1"},
    {"nama": "Nama Anggota 2", "nim": "NIM Anggota 2", "bagian": "Page 2"},
    {"nama": "Nama Anggota 3", "nim": "NIM Anggota 3", "bagian": "Page 3"},
    {"nama": "Muhammad Rasyid", "nim": "NIM Anggota 4", "bagian": "Page 4"},
]

ALUR = [
    ("Data Analytics", "Mengolah dan memahami data ekonomi sebagai dasar analisis."),
    ("Visualization", "Menyajikan informasi melalui grafik dan visualisasi yang informatif."),
    ("Streamlit", "Mengembangkan dashboard interaktif berbasis Python."),
]

TOOLS = ["Python", "Streamlit", "JupyterLab", "GitHub"]


# ==================================================
# FUNGSI BANTU
# ==================================================

def tampil(kode):
    """Rapikan HTML jadi satu baris supaya tidak terbaca sebagai blok kode."""
    rapi = " ".join(baris.strip() for baris in kode.splitlines() if baris.strip())
    st.markdown(rapi, unsafe_allow_html=True)


def inisial(nama):
    kata = nama.split()
    if not kata:
        return "?"
    if len(kata) == 1:
        return kata[0][:2].upper()
    return (kata[0][0] + kata[-1][0]).upper()


# ==================================================
# STYLE
# ==================================================

tampil("""
<style>
.p4-hero {
    position: relative; overflow: hidden; background: #10243E;
    border-radius: 20px; padding: 48px 44px 150px; margin-bottom: 20px;
}
.p4-hero svg { position: absolute; left: 0; bottom: 0; width: 100%; height: 150px; display: block; }
.p4-kode { color: #7DD3D7; font-size: 15px; font-weight: 600; }
.p4-judul {
    color: #FFFFFF; font-size: clamp(38px, 6vw, 64px); font-weight: 800;
    line-height: 1.05; letter-spacing: -0.03em; margin: 10px 0 18px;
}
.p4-isi { color: #D2E1EF; font-size: 17px; line-height: 1.65; max-width: 560px; }

.p4-h2 { font-size: 26px; font-weight: 750; letter-spacing: -0.02em; line-height: 1.2; margin: 32px 0 18px; }

.p4-alur {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
    background: #FFFFFF; border: 1px solid #DCE6EF; border-radius: 16px; overflow: hidden;
}
.p4-langkah { padding: 26px 26px 28px; box-shadow: 1px 1px 0 0 #DCE6EF; }
.p4-langkah-judul { color: #10243E; font-size: 19px; font-weight: 700; margin: 16px 0 8px; }
.p4-langkah-isi { color: #4A5B70; font-size: 15px; line-height: 1.6; }
.p4-langkah svg { width: 34px; height: 34px; display: block; }

.p4-tujuan {
    display: flex; flex-wrap: wrap; gap: 12px 48px; background: #DDF1F0;
    border-radius: 16px; padding: 34px 36px; margin-top: 32px;
}
.p4-tujuan-judul { flex: 1 1 180px; color: #0E6166; font-size: 26px; font-weight: 750; letter-spacing: -0.02em; line-height: 1.2; }
.p4-tujuan-isi { color: #10243E; font-size: 20px; line-height: 1.6; font-weight: 500; flex: 3 1 420px; min-width: 0; }

.p4-tim { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, max(300px, 34%)), 1fr)); gap: 16px; }
.p4-orang {
    display: flex; align-items: center; gap: 18px; background: #FFFFFF;
    border: 1px solid #DCE6EF; border-radius: 16px; padding: 22px;
    transition: border-color .2s ease, box-shadow .2s ease;
}
.p4-orang:hover { border-color: #147D83; box-shadow: 0 8px 22px rgba(16, 36, 62, .10); }
.p4-avatar {
    flex: 0 0 60px; width: 60px; height: 60px; border-radius: 16px; background: #147D83;
    color: #FFFFFF; font-size: 20px; font-weight: 700;
    display: flex; align-items: center; justify-content: center;
}
.p4-data { min-width: 0; flex: 1; }
.p4-nama { color: #10243E; font-size: 18px; font-weight: 700; line-height: 1.3; overflow-wrap: break-word; }
.p4-nim { color: #56677C; font-size: 15px; margin-top: 3px; overflow-wrap: break-word; }
.p4-bagian {
    flex-shrink: 0; color: #0E6166; background: #DDF1F0; border-radius: 8px;
    padding: 5px 10px; font-size: 13px; font-weight: 600; white-space: nowrap;
}

.p4-kaki {
    display: flex; flex-wrap: wrap; gap: 12px 32px; justify-content: space-between;
    border-top: 1px solid rgba(128, 145, 165, .4); margin-top: 40px; padding: 20px 0 8px; font-size: 14px;
}
.p4-kaki b { font-weight: 700; }

@media (max-width: 640px) {
    .p4-hero { padding: 34px 24px 125px; }
    .p4-hero svg { height: 115px; }
    .p4-tujuan { padding: 26px 24px; }
    .p4-tujuan-isi { font-size: 18px; flex-basis: 100%; }
}
@media (prefers-reduced-motion: reduce) { .p4-orang { transition: none; } }
</style>
""")


# ==================================================
# HERO
# ==================================================

tampil(f"""
<div class="p4-hero">
    <div class="p4-kode">Big Data Analytics, {html.escape(KODE_MATKUL)}</div>
    <div class="p4-judul">{html.escape(NAMA_KELOMPOK)}</div>
    <div class="p4-isi">
        Platform analisis data ekonomi berbasis Streamlit untuk menyajikan informasi,
        mengolah data, dan menampilkan visualisasi indikator ekonomi.
    </div>
    <svg viewBox="0 0 1000 150" preserveAspectRatio="none" aria-hidden="true">
        <path d="M0 112 L70 100 L130 108 L200 82 L260 90 L330 60 L385 72 L430 124 L480 130 L540 102 L610 88 L670 94 L740 62 L800 70 L870 38 L930 46 L1000 16 L1000 150 L0 150 Z" fill="#1C4967"></path>
        <path d="M0 112 L70 100 L130 108 L200 82 L260 90 L330 60 L385 72 L430 124 L480 130 L540 102 L610 88 L670 94 L740 62 L800 70 L870 38 L930 46 L1000 16" fill="none" stroke="#7DD3D7" stroke-width="3" stroke-linejoin="round" vector-effect="non-scaling-stroke"></path>
    </svg>
</div>
""")


# ==================================================
# TENTANG PROYEK
# ==================================================

IKON = [
    '<path d="M5 8c0-2 5-4 12-4s12 2 12 4-5 4-12 4S5 10 5 8zM5 8v18c0 2 5 4 12 4s12-2 12-4V8M5 17c0 2 5 4 12 4s12-2 12-4"></path>',
    '<path d="M5 4v26h25M10 23l6-8 5 4 8-11"></path>',
    '<path d="M4 6h26v22H4zM4 12h26M13 12v16M18 18h7M18 23h5"></path>',
]

langkah = "".join(
    f"""
    <div class="p4-langkah">
        <svg viewBox="0 0 34 34" fill="none" stroke="#147D83" stroke-width="2"
             stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ikon}</svg>
        <div class="p4-langkah-judul">{html.escape(judul)}</div>
        <div class="p4-langkah-isi">{html.escape(isi)}</div>
    </div>
    """
    for ikon, (judul, isi) in zip(IKON, ALUR)
)

tampil(f"""
<div class="p4-h2">Tentang proyek</div>
<div class="p4-alur">{langkah}</div>
""")


# ==================================================
# TUJUAN PROYEK
# ==================================================

tampil("""
<div class="p4-tujuan">
    <div class="p4-tujuan-judul">Tujuan proyek</div>
    <div class="p4-tujuan-isi">
        Mengembangkan dashboard berbasis data yang membantu pengguna memahami indikator
        ekonomi melalui penyajian data, pengolahan, dan visualisasi yang mudah dipahami.
    </div>
</div>
""")


# ==================================================
# ANGGOTA KELOMPOK
# ==================================================

kartu = "".join(
    f"""
    <div class="p4-orang">
        <div class="p4-avatar" aria-hidden="true">{html.escape(inisial(orang["nama"]))}</div>
        <div class="p4-data">
            <div class="p4-nama">{html.escape(orang["nama"])}</div>
            <div class="p4-nim">{html.escape(orang["nim"])}</div>
        </div>
        <div class="p4-bagian">{html.escape(orang["bagian"])}</div>
    </div>
    """
    for orang in ANGGOTA
)

tampil(f"""
<div class="p4-h2">Anggota kelompok</div>
<div class="p4-tim">{kartu}</div>
""")


# ==================================================
# FOOTER
# ==================================================

tampil(f"""
<div class="p4-kaki">
    <div><b>{html.escape(NAMA_KELOMPOK)}</b>, {html.escape(KODE_MATKUL)}</div>
    <div>Dibuat dengan {html.escape(", ".join(TOOLS))}</div>
</div>
""")