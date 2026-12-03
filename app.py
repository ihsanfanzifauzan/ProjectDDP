import pandas as pd
import streamlit as st

st.set_page_config(page_title="Antri Sehat", page_icon="🏥")

# Memanggil CSS
with open("style.css") as file:
    st.markdown(
        f"<style>{file.read()}</style>",
        unsafe_allow_html=True
    )

# Data dokter, dipakai oleh semua halaman (hari_ke: 0 = Senin, 1 = Selasa, dst.)
st.session_state.dokter = {
    "Poli Umum": {"nama": "dr. Nicholas", "kode": "U", "hari": "Senin", "hari_ke": 0,
                  "jam": ["08:00", "09:00", "10:00", "11:00"], "praktik": "08:00 - 12:00",
                  "ruangan": "Ruang 1"},
    "Poli Anak": {"nama": "dr. Alex", "kode": "A", "hari": "Selasa", "hari_ke": 1,
                  "jam": ["09:00", "10:00", "11:00", "12:00"], "praktik": "09:00 - 13:00",
                  "ruangan": "Ruang 2"},
    "Poli Gigi": {"nama": "dr. Grace", "kode": "G", "hari": "Rabu", "hari_ke": 2,
                  "jam": ["10:00", "11:00", "12:00", "13:00"], "praktik": "10:00 - 14:00",
                  "ruangan": "Ruang 3"},
}

# Data antrean, dibaca sekali dari data_pasien.csv
if "antrean" not in st.session_state:
    try:
        df = pd.read_csv("data_pasien.csv")
        df["tanggal"] = pd.to_datetime(df["tanggal"]).dt.date
    except FileNotFoundError:
        df = pd.DataFrame(columns=["kode", "nama", "poli", "tanggal", "jam", "status"])

    menunggu = df[df["status"] == "menunggu"]
    dipanggil = df[df["status"] == "dipanggil"]

    st.session_state.antrean = menunggu.drop(columns="status").to_dict("records")
    st.session_state.riwayat = dipanggil.drop(columns="status").to_dict("records")
    st.session_state.dipanggil = dipanggil["kode"].iloc[-1] if len(dipanggil) else "-"

# Navigasi halaman disembunyikan dari sidebar otomatis
halaman = st.navigation([
    st.Page("beranda.py", title="Beranda", icon="🏠"),
    st.Page("pendaftaran.py", title="Pendaftaran", icon="📝"),
    st.Page("jadwaldokter.py", title="Jadwal Dokter", icon="📅"),
    st.Page("GrafikRiwayatKunjungan.py", title="Grafik Kunjungan", icon="📊"),
], position="hidden")

# Sidebar custom
with st.sidebar:
    st.markdown("""
        <h2 style="margin-bottom: 20px;">
            🏥 Antri Sehat
        </h2>
    """, unsafe_allow_html=True)

    st.page_link("beranda.py", label="Beranda", icon="🏠")
    st.page_link("pendaftaran.py", label="Pendaftaran", icon="📝")
    st.page_link("jadwaldokter.py", label="Jadwal Dokter", icon="📅")
    st.page_link("GrafikRiwayatKunjungan.py", label="Grafik Kunjungan", icon="📊")

# Menjalankan halaman yang dipilih
halaman.run()
