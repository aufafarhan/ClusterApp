import streamlit as st
import pandas as pd
from sklearn.cluster import KMeans, DBSCAN, AgglomerativeClustering
from utils import apply_custom_css

st.set_page_config(page_title="Clustering", layout="wide")
apply_custom_css()

st.title("Clustering Configuration")

# Cek Data Sumber (PCA atau Original)
if 'data_for_clustering' in st.session_state:
    df = st.session_state['data_for_clustering']
    is_pca = True
    st.info("Menggunakan Data hasil PCA.")
elif 'data_clean' in st.session_state:
    df = st.session_state['data_clean'].select_dtypes(include='number')
    is_pca = False
    st.info("Menggunakan Data Original.")
else:
    st.error("Data tidak ditemukan.")
    st.stop()

col_left, col_right = st.columns(2)

with col_left:
    with st.container(border=True):
        st.subheader("Algoritma Clustering")
        # Skenario 6: Pilihan Algoritma
        algo = st.radio("Pilih Metode:", ["K-Means", "DBSCAN", "Hierarchical Clustering"])

with col_right:
    with st.container(border=True):
        st.subheader("Parameter Settings")
        
        # Parameter Dinamis sesuai Algoritma
        if algo == "K-Means":
            k_val = st.number_input("Jumlah Cluster (K)", 2, 10, 3)
            max_iter = st.number_input("Max Iterations", 100, 1000, 300)
            model = KMeans(n_clusters=k_val, max_iter=max_iter, random_state=42, n_init=10)
            
        elif algo == "DBSCAN":
            eps = st.number_input("Epsilon (ε)", 0.1, 10.0, 0.5, step=0.1)
            min_s = st.number_input("Min Samples", 2, 20, 5)
            metric_db = st.selectbox("Distance Metric", ["euclidean", "manhattan", "cosine"])
            model = DBSCAN(eps=eps, min_samples=min_s, metric=metric_db)
            
        elif algo == "Hierarchical Clustering":
            k_h = st.number_input("Jumlah Cluster", 2, 10, 3)
            link = st.selectbox("Linkage Method", ["ward", "complete", "average"])
            metric_h = "euclidean"
            if link != "ward":
                metric_h = st.selectbox("Distance Metric", ["euclidean", "manhattan", "cosine"])
            model = AgglomerativeClustering(n_clusters=k_h, linkage=link, metric=metric_h)

# Feature Selection Dinamis (Jika bukan PCA)
selected_cols = df.columns.tolist()
if not is_pca:
    with st.container(border=True):
        st.subheader("Feature Selection")
        cols = st.columns(4)
        selected_cols = []
        for i, col in enumerate(df.columns):
            with cols[i % 4]:
                if st.checkbox(col, value=True):
                    selected_cols.append(col)

if st.button("Run Clustering ▶️", type="primary"):
    X_train = df[selected_cols]
    try:
        labels = model.fit_predict(X_train)
        
        # Simpan Hasil ke Session
        st.session_state['cluster_labels'] = labels
        st.session_state['cluster_data'] = X_train.copy()
        st.session_state['cluster_data']['Cluster'] = labels.astype(str)
        
        st.success("Clustering Selesai!")
        st.switch_page("pages/6_Visualisasi.py") # Auto redirect
    except Exception as e:
        st.error(f"Error: {e}")