import streamlit as st
import pandas as pd

st.sidebar.title("Navigation")
st.sidebar.success("AI Driven Customer Insights")

st.title("📈 Dashboard")

df = pd.read_csv("data/mall_customers.csv")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Customers", len(df))

with col2:
    st.metric(
        "Average Income",
        round(df['Annual Income (k$)'].mean(), 2)
    )

with col3:
    st.metric(
        "Average Spending Score",
        round(df['Spending Score (1-100)'].mean(), 2)
    )

st.subheader("Dataset Preview")

st.dataframe(df.head(10))