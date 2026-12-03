import streamlit as st

st.title("🩺 Jadwal Dokter")

pilihan = st.selectbox("Pilih Poli", ["Semua Poli"] + list(st.session_state.dokter))

for poli, dokter in st.session_state.dokter.items():
    if pilihan == "Semua Poli" or pilihan == poli:
        with st.container(border=True):
            st.subheader(dokter["nama"])
            st.write(f"**Poli:** {poli}")
            st.write(f"**Hari:** {dokter['hari']}")
            st.write(f"**Jam Praktik:** {dokter['praktik']}")
            st.write(f"**Ruangan:** {dokter['ruangan']}")
