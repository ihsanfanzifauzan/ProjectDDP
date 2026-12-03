import pandas as pd
import streamlit as st
from datetime import date, timedelta

def simpan_data():
    kolom = ["kode", "nama", "poli", "tanggal", "jam"]
    antrean = pd.DataFrame(st.session_state.antrean, columns=kolom).assign(status="menunggu")
    riwayat = pd.DataFrame(st.session_state.riwayat, columns=kolom).assign(status="dipanggil")
    pd.concat([antrean, riwayat]).to_csv("data_pasien.csv", index=False)

st.title("ANTRI SEHAT")

st.metric("Nomor yang Sedang Dipanggil", st.session_state.dipanggil)
st.write(f"Pasien menunggu: {len(st.session_state.antrean)} orang")

st.divider()
st.subheader("Sisa Kuota Jadwal Terdekat")

semua = st.session_state.antrean + st.session_state.riwayat

for poli, dokter in st.session_state.dokter.items():
    # Cari tanggal praktik terdekat
    selisih = (dokter["hari_ke"] - date.today().weekday()) % 7
    tanggal = date.today() + timedelta(days=selisih)

    # Hitung pasien yang sudah daftar
    terdaftar = 0
    for pasien in semua:
        if pasien["poli"] == poli and pasien["tanggal"] == tanggal:
            terdaftar += 1

    st.write(f"**{poli}** ({tanggal:%d-%m-%Y}): {20 - terdaftar} dari 20")

if st.button("Ambil Antrean"):
    st.switch_page("pendaftaran.py")

if st.button("Panggil Antrean Berikutnya"):
    if st.session_state.antrean:
        pasien = min(st.session_state.antrean, key=lambda p: p["tanggal"])
        st.session_state.antrean.remove(pasien)
        st.session_state.riwayat.append(pasien)
        st.session_state.dipanggil = pasien["kode"]
        simpan_data()
        st.rerun()
    else:
        st.warning("Tidak ada antrean yang menunggu.")