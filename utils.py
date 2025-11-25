import streamlit as st

def apply_custom_css():
    st.markdown("""
        <style>
        /* Mengubah container tabel dan grafik menjadi kotak putih (Card Style) */
        div.stDataFrame, div.stPlotlyChart, div[data-testid="stMetric"] {
            background-color: white;
            padding: 1rem;
            border-radius: 10px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        }
        /* Judul Halaman */
        h1 {
            color: #4c1d95;
        }
        </style>
    """, unsafe_allow_html=True)