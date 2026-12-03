import pandas as pd
import streamlit as st
from datetime import date, datetime

st.title("🎫 Pendaftaran Pasien")

def simpan_data():
    kolom = ["kode", "nama", "poli", "tanggal", "jam"]
    antrean = pd.DataFrame(st.session_state.antrean, columns=kolom).assign(status="menunggu")
    riwayat = pd.DataFrame(st.session_state.riwayat, columns=kolom).assign(status="dipanggil")
    pd.concat([antrean, riwayat]).to_csv("data_pasien.csv", index=False)

# Tampilkan pesan setelah halaman dimuat ulang
if "pesan" in st.session_state:
    st.success(st.session_state.pop("pesan"))

nama = st.text_input("Nama Pasien").strip()
poli = st.selectbox("Pilih Poli", list(st.session_state.dokter))
dokter = st.session_state.dokter[poli]
st.info(f"{dokter['nama']}, setiap {dokter['hari']}, {dokter['praktik']}, {dokter['ruangan']}")

tanggal = st.date_input("Tanggal Kunjungan", min_value=date.today())
jam = st.selectbox("Jam Kunjungan", dokter["jam"])

if st.button("Ambil Nomor Antrean", type="primary"):
    semua = st.session_state.antrean + st.session_state.riwayat

    # Pasien di poli dan tanggal yang sama
    terdaftar = []
    for pasien in semua:
        if pasien["poli"] == poli and pasien["tanggal"] == tanggal:
            terdaftar.append(pasien["nama"].lower())

    if nama == "":
        st.error("Nama pasien wajib diisi.")
    elif tanggal.weekday() != dokter["hari_ke"]:
        st.error(f"Pilih tanggal yang jatuh pada hari {dokter['hari']}.")
    elif tanggal == date.today() and jam <= datetime.now().strftime("%H:%M"):
        st.error("Jam tersebut sudah lewat.")
    elif nama.lower() in terdaftar:
        st.error("Pasien ini sudah terdaftar.")
    elif len(terdaftar) >= 20:
        st.error("Kuota sudah penuh.")
    else:
        kode = f"{dokter['kode']}-{len(terdaftar) + 1:03d}"
        st.session_state.antrean.append(
            {"kode": kode, "nama": nama, "poli": poli, "tanggal": tanggal, "jam": jam}
        )
        st.session_state.pesan = f"Berhasil! Nomor antrean {nama}: {kode}"
        st.rerun()

st.metric("Sedang Dipanggil", st.session_state.dipanggil)

st.divider()
if st.button("Reset Semua Antrean"):
    st.session_state.antrean = []
    st.session_state.riwayat = []
    st.session_state.dipanggil = "-"
    st.session_state.pesan = "Semua antrean sudah direset."
    st.rerun()
