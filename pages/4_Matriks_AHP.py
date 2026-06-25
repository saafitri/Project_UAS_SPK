import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Matriks AHP", page_icon="🔢", layout="wide")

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

st.subheader("🔢 Matriks Perbandingan Berpasangan AHP")
st.info("Matriks perbandingan berpasangan digunakan untuk menentukan tingkat kepentingan antar kriteria. Nilai pada tabel menunjukkan seberapa penting kriteria baris dibanding kriteria kolom.")

# ── Data ─────────────────────────────────────────────────
kriteria = ["Matematika", "Bahasa Inggris", "Minat Teknologi", "Kreativitas", "Komunikasi"]
jml_kriteria = len(kriteria)

matriks = np.array([
    [1,    3,    2,    5,    7],
    [1/3,  1,    1/2,  3,    5],
    [1/2,  2,    1,    4,    6],
    [1/5,  1/3,  1/4,  1,    3],
    [1/7,  1/5,  1/6,  1/3,  1],
])

data_jurusan = {
    "Jurusan": ["Teknik Informatika","Sistem Informasi","Teknik Industri","DKV",
                "Ilmu Komunikasi","Manajemen","Akuntansi","Pendidikan Bahasa Inggris"],
    "Matematika":      [95, 90, 88, 72, 70, 80, 86, 68],
    "Bahasa Inggris":  [82, 88, 80, 78, 92, 85, 80, 98],
    "Minat Teknologi": [98, 92, 85, 75, 68, 72, 70, 60],
    "Kreativitas":     [75, 80, 78, 98, 90, 82, 75, 85],
    "Komunikasi":      [78, 82, 80, 88, 95, 90, 82, 92]
}
df = pd.DataFrame(data_jurusan)

# ── 1. Matriks Perbandingan ───────────────────────────────
st.markdown("#### 1️⃣ Matriks Perbandingan Berpasangan")
matriks_df = pd.DataFrame(matriks, index=kriteria, columns=kriteria).round(3)
st.dataframe(matriks_df, use_container_width=True)

st.markdown("""
| Nilai | Keterangan |
|-------|------------|
| 1 | Sama penting |
| 3 | Sedikit lebih penting |
| 5 | Lebih penting |
| 7 | Sangat lebih penting |
| 9 | Mutlak lebih penting |
| 2,4,6,8 | Nilai tengah |
""")

st.markdown("---")

# ── 2. Normalisasi ────────────────────────────────────────
st.markdown("#### 2️⃣ Matriks Normalisasi")
jumlah_kolom = matriks.sum(axis=0)
matriks_norm = matriks / jumlah_kolom
matriks_norm_df = pd.DataFrame(matriks_norm, index=kriteria, columns=kriteria).round(4)
st.dataframe(matriks_norm_df, use_container_width=True)

st.markdown("---")

# ── 3. Bobot Prioritas ────────────────────────────────────
st.markdown("#### 3️⃣ Bobot Prioritas (Eigenvector)")
bobot = matriks_norm.mean(axis=1)
bobot_df = pd.DataFrame({
    "Kriteria": kriteria,
    "Bobot": bobot.round(4),
    "Bobot (%)": (bobot * 100).round(2)
})
bobot_df.index = range(1, len(bobot_df) + 1)
st.dataframe(bobot_df, use_container_width=True)

st.markdown("---")

# ── 4. Nilai Terbobot Per Jurusan ─────────────────────────
st.markdown("#### 4️⃣ Nilai Terbobot Per Jurusan")

df_norm = df.copy()
for k in kriteria:
    df_norm[k] = (df[k] / df[k].max()).round(4)

df_terbobot = df.copy()
for i, k in enumerate(kriteria):
    df_terbobot[k] = (df_norm[k] * bobot[i]).round(4)
df_terbobot["Nilai Akhir"] = df_terbobot[kriteria].sum(axis=1).round(4)
df_terbobot = df_terbobot.sort_values("Nilai Akhir", ascending=False).reset_index(drop=True)
df_terbobot.index = range(1, len(df_terbobot) + 1)

jurusan_pilih = st.selectbox("Pilih Jurusan untuk detail perhitungan:", df["Jurusan"])

baris      = df[df["Jurusan"] == jurusan_pilih].iloc[0]
baris_norm = df_norm[df_norm["Jurusan"] == jurusan_pilih].iloc[0]

detail = pd.DataFrame({
    "Kriteria":          kriteria,
    "Nilai Asli":        [baris[k] for k in kriteria],
    "Nilai Maks":        [df[k].max() for k in kriteria],
    "Nilai Normalisasi": [round(baris_norm[k], 4) for k in kriteria],
    "Bobot":             [round(bobot[i], 4) for i in range(jml_kriteria)],
    "Nilai Terbobot":    [round(baris_norm[k] * bobot[i], 4) for i, k in enumerate(kriteria)]
})
detail.index = range(1, len(detail) + 1)
st.dataframe(detail, use_container_width=True)

total = detail["Nilai Terbobot"].sum()
st.success(f"**Total Nilai Akhir {jurusan_pilih}: {round(total, 4)} ({round(total * 100, 2)}%)**")

st.markdown("---")
st.markdown("#### 📊 Ranking Semua Jurusan")
st.dataframe(df_terbobot[["Jurusan", "Nilai Akhir"]], use_container_width=True)
