import streamlit as st
import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

st.sidebar.title("Navigation")
st.sidebar.success("AI Driven Customer Insights")

st.title("🎯 Customer Segmentation")

df = pd.read_csv("data/mall_customers.csv")

X = df[['Annual Income (k$)', 'Spending Score (1-100)']]

kmeans = KMeans(
    n_clusters=5,
    random_state=42
)

df['Cluster'] = kmeans.fit_predict(X)

fig, ax = plt.subplots(figsize=(8,6))

ax.scatter(
    df['Annual Income (k$)'],
    df['Spending Score (1-100)'],
    c=df['Cluster']
)

ax.set_xlabel("Annual Income")
ax.set_ylabel("Spending Score")
ax.set_title("Customer Segments")

st.pyplot(fig)

st.dataframe(df.head())