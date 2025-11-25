import streamlit as st
import pandas as pd
from utils import apply_custom_css

st.set_page_config(page_title="Input Data", layout="wide")
apply_custom_css()

st.title("Input Data")
st.write("Upload dataset Anda dalam format CSV.")

# Skenario 2: Upload CSV
with st.container(border=True):
    uploaded_file = st.file_uploader("Drag and drop CSV file here", type=["csv"])

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        
        # Simpan ke Session State (Memori)
        st.session_state['data_raw'] = df
        
        # Reset state preprocessing jika ada data baru masuk
        if 'data_clean' in st.session_state:
            del st.session_state['data_clean']
            st.session_state['history'] = {'dup': False, 'miss': False, 'out': False}
        
        st.success("File berhasil diupload!")
        
        # Tampilkan Tabel (Dinamis sesuai file)
        st.subheader("Data Preview")
        st.dataframe(df, use_container_width=True)
        
    except Exception as e:
        st.error(f"Error: {e}")

elif 'data_raw' in st.session_state:
    st.subheader("Data Preview (Tersimpan)")
    st.dataframe(st.session_state['data_raw'], use_container_width=True)