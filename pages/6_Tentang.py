import streamlit as st

st.set_page_config(page_title="Tentang", page_icon="ℹ️", layout="wide")

st.markdown("""
<style>
.stApp { background: #f8fafc; }
section[data-testid="stSidebar"] { background: linear-gradient(180deg, #4338ca, #6366f1); }
section[data-testid="stSidebar"] * { color: white !important; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style='background: linear-gradient(to right, #4f46e5, #7c3aed);
padding: 20px; border-radius: 20px; color: white; text-align: center;
margin-bottom: 30px; box-shadow: 0 8px 20px rgba(0,0,0,0.15);'>
<h1 style='color:white; font-size:38px;'>Pemilihan Jurusan Kuliah Terbaik</h1>
<p style='font-size:16px;'>Sistem pendukung keputusan untuk membantu menentukan jurusan kuliah terbaik.</p>
</div>
""", unsafe_allow_html=True)

st.subheader("ℹ️ Tentang Aplikasi")

st.markdown("""
<div style="background:white; padding:25px; border-radius:15px;
border-left:5px solid #2563eb; box-shadow:0 2px 8px rgba(0,0,0,0.08);">
<p>Sistem Pendukung Keputusan (SPK) Pemilihan Jurusan Kuliah Terbaik adalah sebuah aplikasi berbasis web
yang dirancang untuk membantu calon mahasiswa dalam menentukan jurusan kuliah
yang paling sesuai dengan kemampuan akademik, minat, dan potensi diri mereka.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    st.info("""
    🎯 **Tujuan Aplikasi**

    1. Mempermudah proses pemilihan jurusan secara sistematis dan berbasis data.
    2. Mengurangi risiko salah jurusan yang sering menjadi penyebab mahasiswa tidak bersemangat.
    3. Memberikan rekomendasi objektif berdasarkan kriteria nilai akademik, minat, dan bakat.
    4. Membantu orang tua dan siswa berdiskusi dengan landasan yang lebih terukur.
    """)
with col2:
    st.info("""
    ⚙️ **Metode yang Digunakan**

    **AHP — Analytical Hierarchy Process**
    Digunakan untuk menentukan bobot setiap kriteria penilaian melalui perbandingan berpasangan.

    **SAW — Simple Additive Weighting**
    Digunakan untuk menghitung skor setiap alternatif jurusan dan menghasilkan peringkat.
    """)

st.markdown("---")
st.subheader("Kriteria Penilaian")

col1, col2, col3, col4, col5 = st.columns(5)
for col, icon, nama in zip(
    [col1, col2, col3, col4, col5],
    ["📐", "🇬🇧", "🖥️", "✏️", "👥"],
    ["Matematika", "Bahasa Inggris", "Teknologi", "Kreativitas", "Komunikasi"]
):
    with col:
        st.markdown(f"""
        <div style="background:#ffffff; padding:15px; border-radius:12px;
        text-align:center; box-shadow:0 2px 8px rgba(0,0,0,0.05);">
        <div style="font-size:28px;">{icon}</div>
        <b>{nama}</b>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")
st.subheader("Profil Pengembang")
st.success("""
Nama         : Nabila Anggraini & Lisa Rahma Fitri\n
Mata Kuliah  : Sistem Pendukung Keputusan\n
Project      : SPK Pemilihan Jurusan Kuliah\n
Universitas  : STT Terpadu Nurul Fikri
""")
st.markdown("---")
st.caption("© 2026 SPK Pemilihan Jurusan Kuliah. Dibuat sebagai implementasi metode AHP dan SAW dalam membantu pengambilan keputusan.")
