import streamlit as st
import pandas as pd
import numpy as np
from scipy import stats
from utils import apply_custom_css

st.set_page_config(page_title="Preprocessing", layout="wide")
apply_custom_css()

st.title("Preprocessing Data")

# Cek apakah data sudah diupload
if 'data_raw' not in st.session_state:
    st.warning("Silakan upload data terlebih dahulu di menu Input Data.")
    st.stop()

# Inisialisasi Data
if 'data_clean' not in st.session_state:
    st.session_state['data_clean'] = st.session_state['data_raw'].copy()
if 'history' not in st.session_state:
    st.session_state['history'] = {'dup': False, 'miss': False, 'out': False}

df_curr = st.session_state['data_clean']

st.subheader("Data Asli")
st.dataframe(st.session_state['data_raw'].head(), use_container_width=True)

st.divider()
st.subheader("Preprocessing Options")

col1, col2, col3 = st.columns(3)

# Skenario 3: Tombol Preprocessing (Disable setelah diklik)
with col1:
    if st.button("🗑️ Remove Duplicates", disabled=st.session_state['history']['dup'], use_container_width=True):
        st.session_state['data_clean'] = df_curr.drop_duplicates()
        st.session_state['history']['dup'] = True
        st.rerun()

with col2:
    if st.button("🩹 Handle Missing Values", disabled=st.session_state['history']['miss'], use_container_width=True):
        # Isi missing value numeric dengan Mean
        num_cols = df_curr.select_dtypes(include=np.number).columns
        df_curr[num_cols] = df_curr[num_cols].fillna(df_curr[num_cols].mean())
        st.session_state['data_clean'] = df_curr
        st.session_state['history']['miss'] = True
        st.rerun()

with col3:
    if st.button("⚠️ Detect Outliers (Z-Score)", disabled=st.session_state['history']['out'], use_container_width=True):
        num_cols = df_curr.select_dtypes(include=np.number).columns
        z_scores = np.abs(stats.zscore(df_curr[num_cols]))
        # Keep data dengan Z-score < 3
        st.session_state['data_clean'] = df_curr[(z_scores < 3).all(axis=1)]
        st.session_state['history']['out'] = True
        st.rerun()

st.success("Data Terproses (Siap Analisis)")
st.dataframe(st.session_state['data_clean'], use_container_width=True)