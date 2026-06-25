import streamlit as st

st.set_page_config(page_title="SPK Pemilihan Jurusan", page_icon="🎓", layout="wide")

st.markdown("""
<style>
.stApp { background: #f8fafc; }
[data-testid="metric-container"] {
    background-color: white; border-radius: 15px;
    padding: 20px; box-shadow: 0px 4px 15px rgba(0,0,0,0.08);
}
section[data-testid="stSidebar"] { background: linear-gradient(180deg, #4338ca, #6366f1); }
section[data-testid="stSidebar"] * { color: white !important; }
.stDataFrame { border-radius: 15px; }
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

col1, col2, col3 = st.columns(3)
col1.metric("Jumlah Jurusan", "8")
col2.metric("Jumlah Kriteria", "5")
col3.metric("Metode", "AHP + SAW")

st.markdown("<br>", unsafe_allow_html=True)
st.subheader("Mulai Eksplorasi Jurusan")
st.info("Website ini dapat membantu anda memilih jurusan kuliah terbaik sesuai dengan kemampuan akademik dan minat yang anda miliki.")

st.subheader("Langkah Penggunaan")
col1, col2, col3 = st.columns(3)
with col1:
    st.info("**1. Tes Jurusan**\n\nMasukan nilai kemampuan dan minat yang anda miliki.")
with col2:
    st.info("**2. Sistem Menghitung**\n\nAHP dan SAW digunakan untuk mengolah data.")
with col3:
    st.info("**3. Dapatkan Rekomendasi**\n\nJurusan dengan tingkat kecocokan tertinggi akan ditampilkan.")
