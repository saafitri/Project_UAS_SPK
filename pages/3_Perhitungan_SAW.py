import streamlit as st
import pandas as pd

st.set_page_config(page_title="Perhitungan SAW", page_icon="📊", layout="wide")

st.markdown("""
<style>
.stApp { background: #f8fafc; }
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

# ── Data & Kalkulasi ─────────────────────────────────────
data = {
    "Jurusan": ["Teknik Informatika","Sistem Informasi","Teknik Industri","DKV",
                "Ilmu Komunikasi","Manajemen","Akuntansi","Pendidikan Bahasa Inggris"],
    "Matematika":      [95, 90, 88, 72, 70, 80, 86, 68],
    "Bahasa Inggris":  [82, 88, 80, 78, 92, 85, 80, 98],
    "Minat Teknologi": [98, 92, 85, 75, 68, 72, 70, 60],
    "Kreativitas":     [75, 80, 78, 98, 90, 82, 75, 85],
    "Komunikasi":      [78, 82, 80, 88, 95, 90, 82, 92]
}
df = pd.DataFrame(data)

bobot = {
    "Matematika": 0.42, "Bahasa Inggris": 0.16,
    "Minat Teknologi": 0.26, "Kreativitas": 0.09, "Komunikasi": 0.07
}
kriteria = list(bobot.keys())

normalisasi = df.copy()
for k in kriteria:
    normalisasi[k] = (df[k] / df[k].max()).round(4)

normalisasi["Nilai Akhir"] = normalisasi[kriteria].apply(
    lambda row: round(sum(row[k] * bobot[k] for k in kriteria) * 100, 2), axis=1
)

# ── UI ───────────────────────────────────────────────────
st.subheader("📊 Proses Perhitungan SAW")
st.info("""
Tabel berikut menunjukkan proses normalisasi data dan perhitungan nilai akhir setiap jurusan.
Semakin tinggi nilai akhir yang diperoleh, maka semakin tinggi tingkat rekomendasi jurusan tersebut.
""")
st.dataframe(normalisasi, use_container_width=True)
