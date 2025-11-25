import streamlit as st
import plotly.express as px
import pandas as pd
from sklearn.metrics import silhouette_score
from utils import apply_custom_css

st.set_page_config(page_title="Visualisasi", layout="wide")
apply_custom_css()

st.title("Data Visualization")

if 'cluster_data' not in st.session_state:
    st.warning("Belum ada hasil clustering.")
    st.stop()

df_res = st.session_state['cluster_data']
labels = df_res['Cluster'].astype(float).astype(int)

# 1. Metrik Utama
c1, c2, c3 = st.columns(3)
c1.metric("Total Data", len(df_res))
c2.metric("Jumlah Cluster", len(set(labels)) - (1 if -1 in labels else 0))
try:
    score = silhouette_score(df_res.drop(columns='Cluster'), labels)
    c3.metric("Silhouette Score", f"{score:.3f}")
except:
    c3.metric("Silhouette Score", "N/A")

# 2. Pengaturan Visualisasi (Dinamis Dropdown)
with st.container(border=True):
    st.subheader("Visualization Settings")
    sc1, sc2, sc3 = st.columns(3)
    
    chart_type = sc1.selectbox("Tipe Grafik", ["Scatter Plot", "Bar Chart", "Line Chart"])
    # Dropdown otomatis mengambil nama kolom dari CSV
    cols = [c for c in df_res.columns if c != 'Cluster']
    x_axis = sc2.selectbox("Sumbu X", cols, index=0)
    y_axis = sc3.selectbox("Sumbu Y", cols, index=1 if len(cols)>1 else 0)

# 3. Grafik
with st.container(border=True):
    if chart_type == "Scatter Plot":
        fig = px.scatter(df_res, x=x_axis, y=y_axis, color='Cluster', 
                         title=f"{x_axis} vs {y_axis}", template="plotly_white")
    elif chart_type == "Bar Chart":
        avg_df = df_res.groupby('Cluster')[y_axis].mean().reset_index()
        fig = px.bar(avg_df, x='Cluster', y=y_axis, color='Cluster', title=f"Rata-rata {y_axis}")
    else:
        fig = px.line(df_res.sort_values(x_axis), x=x_axis, y=y_axis, color='Cluster')

    st.plotly_chart(fig, use_container_width=True)

# 4. Tabel Ringkasan (Cluster Summary)
with st.container(border=True):
    st.subheader("Cluster Summary")
    summary = df_res.groupby('Cluster').mean()
    summary['Count'] = df_res['Cluster'].value_counts()
    st.dataframe(summary, use_container_width=True)