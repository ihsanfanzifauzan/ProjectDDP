import streamlit as st

st.title("📊 Grafik Kunjungan Pasien")

semua = st.session_state.antrean + st.session_state.riwayat

if semua:
    daftar_poli = list(st.session_state.dokter)
    semua_poli = [pasien["poli"] for pasien in semua]
    jumlah = [semua_poli.count(poli) for poli in daftar_poli]

    st.bar_chart({"Poli": daftar_poli, "Jumlah": jumlah}, x="Poli", y="Jumlah")
else:
    st.info("Belum ada data pendaftaran.")
