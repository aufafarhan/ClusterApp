import streamlit as st
from utils import apply_custom_css

st.set_page_config(page_title="ClusterApp", layout="wide", page_icon="🔮")
apply_custom_css()

# Header
st.title("SISTEM CLUSTERING DATA")
st.markdown("Machine Learning Platform untuk Analisis Pola Data")
st.divider()

col_hero, col_info = st.columns([1.5, 1])

with col_hero:
    st.info("### Selamat Datang")
    st.write("""
    Aplikasi ini dirancang khusus untuk melakukan analisis clustering pada dataset Anda.
    Sistem akan memandu Anda dari input data hingga visualisasi hasil secara otomatis.
    """)
    
    # Skenario 1: Tombol Mulai langsung pindah ke Input Data
    if st.button("Mulai Sekarang 🚀", type="primary"):
        st.switch_page("pages/1_Input_Data.py")

with col_info:
    st.success("### Fitur Utama")
    st.markdown("""
    * 📂 **Input CSV** (Drag & Drop)
    * 🧹 **Preprocessing** (Clean Data)
    * 📉 **Elbow Method** (Optimal K)
    * 🧬 **PCA Analysis** (Reduksi Dimensi)
    * 🤖 **Clustering** (K-Means, DBSCAN, Hierarchical)
    """)