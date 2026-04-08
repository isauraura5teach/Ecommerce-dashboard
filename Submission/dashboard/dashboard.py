import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("main_data.csv")

st.title("E-Commerce Sales Dashboard")

category = st.selectbox(
    "Pilih Kategori Produk",
    df["product_category_name"].dropna().unique()
)

filtered_df = df[df["product_category_name"] == category]

st.subheader("Total Sales")
st.write(filtered_df["price"].sum())

filtered_df["order_purchase_timestamp"] = pd.to_datetime(
    filtered_df["order_purchase_timestamp"]
)

trend = filtered_df.groupby(
    filtered_df["order_purchase_timestamp"].dt.date
)["price"].sum()

fig, ax = plt.subplots()
trend.plot(ax=ax)

st.pyplot(fig)