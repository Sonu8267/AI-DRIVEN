import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.sidebar.title("Navigation")
st.sidebar.success("AI Driven Customer Insights")

st.title("📊 Customer Analytics")

df = pd.read_csv("data/mall_customers.csv")

st.subheader("Age Distribution")

fig1, ax1 = plt.subplots()

ax1.hist(df['Age'], bins=10)

ax1.set_xlabel("Age")
ax1.set_ylabel("Customers")

st.pyplot(fig1)

st.subheader("Income Distribution")

fig2, ax2 = plt.subplots()

ax2.hist(df['Annual Income (k$)'], bins=10)

ax2.set_xlabel("Annual Income")

st.pyplot(fig2)

st.subheader("Spending Score Distribution")

fig3, ax3 = plt.subplots()

ax3.hist(df['Spending Score (1-100)'], bins=10)

ax3.set_xlabel("Spending Score")

st.pyplot(fig3)

st.subheader("Gender Distribution")

gender_counts = df['Gender'].value_counts()

fig4, ax4 = plt.subplots()

ax4.pie(
    gender_counts,
    labels=gender_counts.index,
    autopct='%1.1f%%'
)

st.pyplot(fig4)