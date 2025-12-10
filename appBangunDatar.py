import streamlit as st

# halaman utama
st.title('aplikasi perhitungan luas bangun datar')
st.header('ini buatan anak SI')

menu = st.sidebar.selectbox(
    'pilih apk',
    ['luas persegi', 'luas segitiga', 'luas jajargenjang']
)

if menu == 'luas persegi':
    st.write('ini halaman untuk menghitung luas persegi')
    st.image('https://share.google/ZEDGm7g8mKlMpZ9yQ')
    sisi = st.number_input('silahkan masukkan sisi', min_value=0)
    if st.button('hitung'):
        luas = sisi * sisi
    st.write(f'luas persegi adalah {luas}')

elif menu == 'luas segitiga':
    st.write('ini halaman untuk menghitung luas segitiga')

elif menu == 'luas jajargenjang':
    st.write('ini halaman untuk menghitung luas jajargenjang')