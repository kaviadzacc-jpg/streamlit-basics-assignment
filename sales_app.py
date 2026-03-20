import streamlit as st
import pandas as pd

# Title and description
st.title("Sales Summary App")
st.subheader("Filter sales data by product category")

# Hardcoded dataset
data = {
    "Product": ["Laptop", "Shirt", "Phone", "Shoes", "Tablet"],
    "Category": ["Electronics", "Clothing", "Electronics", "Clothing", "Electronics"],
    "Sales": [1200, 300, 800, 400, 600]
}

df = pd.DataFrame(data)

# Sidebar filter
category = st.sidebar.selectbox(
    "Select Category",
    df["Category"].unique()
)

# Filter data
filtered_df = df[df["Category"] == category]

# Show filtered table
st.dataframe(filtered_df)

# Line chart
st.line_chart(filtered_df["Sales"])