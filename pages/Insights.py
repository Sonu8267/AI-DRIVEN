import streamlit as st
import pandas as pd

st.sidebar.title("Navigation")
st.sidebar.success("AI Driven Customer Insights")

st.title("🧠 AI Business Insights")

df = pd.read_csv("data/mall_customers.csv")

avg_age = round(df['Age'].mean(),2)
avg_income = round(df['Annual Income (k$)'].mean(),2)
avg_spending = round(df['Spending Score (1-100)'].mean(),2)

st.subheader("Customer Statistics")

st.write("Average Age :", avg_age)

st.write("Average Income :", avg_income)

st.write("Average Spending Score :", avg_spending)

st.subheader("AI Recommendations")

if avg_spending > 50:
    st.success(
        "Customers exhibit high spending behavior. Offer premium products and loyalty rewards."
    )
else:
    st.warning(
        "Customers have moderate spending behavior. Use discounts and promotions."
    )

st.info(
    "Personalized marketing can improve customer engagement and increase revenue."
)

st.subheader("Business Opportunities")

st.write("""
✔ Customer Segmentation

✔ Product Recommendation

✔ Targeted Advertising

✔ Personalized Marketing

✔ Customer Retention

✔ Revenue Growth
""")