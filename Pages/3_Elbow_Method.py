import streamlit as st
import plotly.graph_objects as go
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from utils import apply_custom_css

st.set_page_config(page_title="Elbow Method", layout="wide")
apply_custom_css()

st.title("Elbow Method Analysis")

if 'data_clean' not in st.session_state:
    st.warning("Data belum siap.")
    st.stop()

df = st.session_state['data_clean'].select_dtypes(include='number')

# Skenario 4: Parameter & Distance Metric
with st.container(border=True):
    st.subheader("Parameter Settings")
    c1, c2 = st.columns(2)
    max_k = c1.number_input("Maximum Number of Clusters", 5, 20, 10)
    metric_choice = c2.selectbox("Distance Metric", ["Euclidean", "Manhattan", "Cosine"])
    
    metric_map = {"Euclidean": "euclidean", "Manhattan": "manhattan", "Cosine": "cosine"}

if st.button("Calculate Elbow Method", type="primary"):
    wcss = []
    sil_scores = []
    K_range = range(2, max_k+1)

    with st.spinner("Sedang menganalisis..."):
        for k in K_range:
            kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
            kmeans.fit(df)
            wcss.append(kmeans.inertia_)
            try:
                score = silhouette_score(df, kmeans.labels_, metric=metric_map[metric_choice])
                sil_scores.append(score)
            except:
                sil_scores.append(0)

    # Grafik WCSS (Siku)
    st.subheader("WCSS Analysis (Elbow)")
    fig1 = go.Figure(go.Scatter(x=list(K_range), y=wcss, mode='lines+markers'))
    fig1.update_layout(xaxis_title="Jumlah Cluster (K)", yaxis_title="WCSS", template="plotly_white")
    st.plotly_chart(fig1, use_container_width=True)

    # Grafik Silhouette
    st.subheader("Silhouette Score Analysis")
    fig2 = go.Figure(go.Scatter(x=list(K_range), y=sil_scores, mode='lines+markers', line=dict(color='green')))
    fig2.update_layout(xaxis_title="Jumlah Cluster (K)", yaxis_title="Score", template="plotly_white")
    st.plotly_chart(fig2, use_container_width=True)

    # Tabel Hasil
    best_k = K_range[sil_scores.index(max(sil_scores))]
    st.info(f"Rekomendasi Cluster Optimal: K = {best_k}")
    
    results = {"K": list(K_range), "WCSS": wcss, "Silhouette Score": sil_scores}
    st.dataframe(results, use_container_width=True)