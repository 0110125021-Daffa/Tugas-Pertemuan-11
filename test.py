import streamlit as st

st.title("My First App")
st.write("Hello Mok")
st.write("Made by one")

with st.form("form_data_diri"):
    nama = st.text_input("Nama")
    alamat = st.text_input("Alamat")
    usia= st.slider("Usia:", 0, 100, 25)
    pekerjaan = st.selectbox("Pekerjaan:", ["Mekanik", "Dokter", "Pengangguran"])
    submit = st.form_submit_button("Submit")    

if submit:
    st.success(f"Terima Kasih Mok Telah Isi")
    st.write(f"Nama : {nama}")
    st.write(f"Alamat : {alamat}")
    st.write(f"Usia : {usia}")
    st.write(f"Pekerjaan: {pekerjaan}")