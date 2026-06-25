import streamlit as st
import pandas as pd

st.set_page_config(page_title="Kelola Kriteria", page_icon="⚙️", layout="wide")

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

st.subheader("⚙️ Kelola Kriteria Penilaian")

# ── Inisialisasi Session State ────────────────────────────
if "kriteria_data" not in st.session_state:
    st.session_state.kriteria_data = [
        {"Kriteria": "Matematika",      "Bobot": 0.42, "Keterangan": "Kemampuan logika dan analisis"},
        {"Kriteria": "Bahasa Inggris",  "Bobot": 0.16, "Keterangan": "Kemampuan bahasa internasional"},
        {"Kriteria": "Minat Teknologi", "Bobot": 0.26, "Keterangan": "Ketertarikan di bidang teknologi"},
        {"Kriteria": "Kreativitas",     "Bobot": 0.09, "Keterangan": "Kemampuan berinovasi dan berkreasi"},
        {"Kriteria": "Komunikasi",      "Bobot": 0.07, "Keterangan": "Kemampuan menyampaikan ide"},
    ]

tab1, tab2, tab3, tab4 = st.tabs(["📋 Daftar Kriteria", "➕ Tambah Kriteria", "✏️ Edit Kriteria", "🗑️ Hapus Kriteria"])

# ── TAB 1 — Daftar ───────────────────────────────────────
with tab1:
    st.markdown("#### Daftar Kriteria Saat Ini")
    df_tampil = pd.DataFrame(st.session_state.kriteria_data).copy()
    df_tampil.index = range(1, len(df_tampil) + 1)
    total_bobot = df_tampil["Bobot"].sum()

    st.dataframe(df_tampil, use_container_width=True)

    if abs(total_bobot - 1.0) < 0.01:
        st.success(f"✅ Total bobot: {total_bobot:.2f} — Sudah sesuai (harus = 1.00)")
    else:
        st.warning(f"⚠️ Total bobot: {total_bobot:.2f} — Seharusnya = 1.00, harap sesuaikan bobot!")

    st.markdown("---")
    st.markdown("#### 📊 Visualisasi Bobot")
    st.bar_chart(df_tampil.set_index("Kriteria")["Bobot"])

# ── TAB 2 — Tambah ───────────────────────────────────────
with tab2:
    st.markdown("#### Tambah Kriteria Baru")
    nama_baru  = st.text_input("Nama Kriteria", placeholder="contoh: Kemampuan Analisis")
    bobot_baru = st.number_input("Bobot (0.00 - 1.00)", min_value=0.0, max_value=1.0, value=0.10, step=0.01, format="%.2f")
    ket_baru   = st.text_input("Keterangan", placeholder="contoh: Kemampuan berpikir analitis")

    nama_list = [k["Kriteria"] for k in st.session_state.kriteria_data]

    if st.button("➕ Tambahkan Kriteria"):
        if nama_baru.strip() == "":
            st.error("❌ Nama kriteria tidak boleh kosong!")
        elif nama_baru.strip() in nama_list:
            st.error(f"❌ Kriteria '{nama_baru}' sudah ada!")
        else:
            st.session_state.kriteria_data.append({
                "Kriteria": nama_baru.strip(), "Bobot": bobot_baru, "Keterangan": ket_baru.strip()
            })
            st.success(f"✅ Kriteria '{nama_baru}' berhasil ditambahkan!")
            st.rerun()

    st.info("💡 Pastikan total semua bobot = 1.00 setelah menambahkan kriteria baru.")

# ── TAB 3 — Edit ─────────────────────────────────────────
with tab3:
    st.markdown("#### Edit Kriteria")
    nama_list  = [k["Kriteria"] for k in st.session_state.kriteria_data]
    pilih_edit = st.selectbox("Pilih Kriteria yang ingin diedit:", nama_list, key="edit_select")
    idx_edit   = nama_list.index(pilih_edit)
    data_edit  = st.session_state.kriteria_data[idx_edit]

    nama_edit  = st.text_input("Nama Kriteria",  value=data_edit["Kriteria"], key="nama_edit")
    bobot_edit = st.number_input("Bobot (0.00 - 1.00)", min_value=0.0, max_value=1.0,
                                  value=float(data_edit["Bobot"]), step=0.01, format="%.2f", key="bobot_edit")
    ket_edit   = st.text_input("Keterangan", value=data_edit["Keterangan"], key="ket_edit")

    if st.button("💾 Simpan Perubahan"):
        if nama_edit.strip() == "":
            st.error("❌ Nama kriteria tidak boleh kosong!")
        else:
            duplikat = [k["Kriteria"] for i, k in enumerate(st.session_state.kriteria_data) if i != idx_edit]
            if nama_edit.strip() in duplikat:
                st.error(f"❌ Nama '{nama_edit}' sudah digunakan kriteria lain!")
            else:
                st.session_state.kriteria_data[idx_edit] = {
                    "Kriteria": nama_edit.strip(), "Bobot": bobot_edit, "Keterangan": ket_edit.strip()
                }
                st.success("✅ Kriteria berhasil diperbarui!")
                st.rerun()

# ── TAB 4 — Hapus ────────────────────────────────────────
with tab4:
    st.markdown("#### Hapus Kriteria")
    if len(st.session_state.kriteria_data) <= 1:
        st.error("❌ Minimal harus ada 1 kriteria, tidak bisa dihapus semua.")
    else:
        nama_list    = [k["Kriteria"] for k in st.session_state.kriteria_data]
        pilih_hapus  = st.selectbox("Pilih Kriteria yang ingin dihapus:", nama_list, key="hapus_select")
        idx_hapus    = nama_list.index(pilih_hapus)
        data_hapus   = st.session_state.kriteria_data[idx_hapus]

        st.warning(f"""
        ⚠️ Anda akan menghapus kriteria berikut:
        - **Nama:** {data_hapus['Kriteria']}
        - **Bobot:** {data_hapus['Bobot']}
        - **Keterangan:** {data_hapus['Keterangan']}
        """)

        konfirmasi = st.checkbox("Saya yakin ingin menghapus kriteria ini")
        if st.button("🗑️ Hapus Kriteria", disabled=not konfirmasi):
            st.session_state.kriteria_data.pop(idx_hapus)
            st.success(f"✅ Kriteria '{pilih_hapus}' berhasil dihapus!")
            st.rerun()

    st.markdown("---")
    if st.button("🔄 Reset ke Default"):
        st.session_state.kriteria_data = [
            {"Kriteria": "Matematika",      "Bobot": 0.42, "Keterangan": "Kemampuan logika dan analisis"},
            {"Kriteria": "Bahasa Inggris",  "Bobot": 0.16, "Keterangan": "Kemampuan bahasa internasional"},
            {"Kriteria": "Minat Teknologi", "Bobot": 0.26, "Keterangan": "Ketertarikan di bidang teknologi"},
            {"Kriteria": "Kreativitas",     "Bobot": 0.09, "Keterangan": "Kemampuan berinovasi dan berkreasi"},
            {"Kriteria": "Komunikasi",      "Bobot": 0.07, "Keterangan": "Kemampuan menyampaikan ide"},
        ]
        st.success("✅ Kriteria berhasil direset ke default!")
        st.rerun()
