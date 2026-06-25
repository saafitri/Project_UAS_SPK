import streamlit as st

st.set_page_config(page_title="Informasi Jurusan", page_icon="📚", layout="wide")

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

st.subheader("📚 Informasi Jurusan")

info_jurusan = {
    "Teknik Informatika":       "Mempelajari pemrograman, AI, pengembangan aplikasi, dan jaringan komputer.",
    "Sistem Informasi":         "Menggabungkan teknologi informasi dengan proses bisnis perusahaan.",
    "Teknik Industri":          "Berfokus pada optimasi sistem produksi dan manajemen industri.",
    "DKV":                      "Mempelajari desain grafis, ilustrasi, animasi, dan media visual.",
    "Ilmu Komunikasi":          "Mempelajari komunikasi massa, public speaking, dan media.",
    "Manajemen":                "Mempelajari pengelolaan organisasi dan bisnis.",
    "Akuntansi":                "Berfokus pada laporan keuangan dan audit.",
    "Pendidikan Bahasa Inggris":"Mempelajari bahasa Inggris dan metode pengajarannya."
}

jurusan = st.selectbox("Pilih Jurusan", list(info_jurusan.keys()))
st.info(info_jurusan[jurusan])
