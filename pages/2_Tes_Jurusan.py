import streamlit as st
import pandas as pd

st.set_page_config(page_title="Tes Jurusan", page_icon="🎯", layout="wide")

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

# ── Data ─────────────────────────────────────────────────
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

# ── UI ───────────────────────────────────────────────────
st.subheader("🎯 Tes Minat & Kemampuan")
st.info("Masukkan nilai yang anda miliki pada setiap kriteria, lalu klik tombol Cari Jurusan Terbaik.")

col1, col2 = st.columns(2)
with col1:
    mtk = st.number_input("Nilai Matematika",     min_value=0, max_value=100, value=80)
    ing = st.number_input("Nilai Bahasa Inggris", min_value=0, max_value=100, value=80)
    tek = st.number_input("Minat Teknologi",      min_value=0, max_value=100, value=80)
with col2:
    kre = st.number_input("Kreativitas", min_value=0, max_value=100, value=80)
    kom = st.number_input("Komunikasi",  min_value=0, max_value=100, value=80)

if st.button("🔍 Cari Jurusan Terbaik"):
    input_user = {
        "Matematika": mtk, "Bahasa Inggris": ing,
        "Minat Teknologi": tek, "Kreativitas": kre, "Komunikasi": kom
    }
    hasil = []
    for i in range(len(df)):
        skor = sum((1 - abs(input_user[k] - df.loc[i, k]) / 100) * bobot[k] for k in bobot)
        hasil.append([df.loc[i, "Jurusan"], round(skor * 100, 2)])

    hasil_df = pd.DataFrame(hasil, columns=["Jurusan", "Tingkat Kecocokan (%)"])
    hasil_df = hasil_df.sort_values(by="Tingkat Kecocokan (%)", ascending=False).reset_index(drop=True)
    hasil_df.index = range(1, len(hasil_df) + 1)

    st.subheader("🏆 Hasil Rekomendasi")
    st.dataframe(hasil_df, use_container_width=True)
    st.success(f"Jurusan yang paling direkomendasikan adalah: **{hasil_df.iloc[0]['Jurusan']}**")
