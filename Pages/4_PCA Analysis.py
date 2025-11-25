import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from utils import apply_custom_css

st.set_page_config(page_title="PCA Analysis", layout="wide")
apply_custom_css()

st.title("PCA Analysis")

if 'data_clean' not in st.session_state:
    st.warning("Data belum siap.")
    st.stop()

df = st.session_state['data_clean'].select_dtypes(include='number')

with st.container(border=True):
    st.subheader("PCA Configuration")
    n_comp = st.number_input("Number of Components", 2, len(df.columns), 2)

if st.button("Run PCA Analysis", type="primary"):
    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(df)
    
    pca = PCA(n_components=n_comp)
    pca_res = pca.fit_transform(scaled_data)
    
    # Skenario 5: Component Loadings
    loadings = pd.DataFrame(pca.components_.T, columns=[f"PC{i+1}" for i in range(n_comp)], index=df.columns)
    
    c1, c2 = st.columns([2, 1])
    
    with c1:
        df_pca_plot = pd.DataFrame(pca_res, columns=[f"PC{i+1}" for i in range(n_comp)])
        fig = px.scatter(df_pca_plot, x='PC1', y='PC2', title="PCA Projection (2D)")
        st.plotly_chart(fig, use_container_width=True)
        
    with c2:
        st.subheader("Loadings")
        st.dataframe(loadings.style.background_gradient(cmap="coolwarm"), use_container_width=True)

    # Tombol Use for Clustering
    if st.button("Use for Clustering"):
        st.session_state['data_for_clustering'] = df_pca_plot
        st.session_state['is_pca'] = True
        st.success("Data PCA tersimpan untuk tahap Clustering!")