import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
st.set_page_config(page_title="Sales Performance Dashboard", layout="wide") 
st.title("📈Sales Performance Dashboard")
# Sample data
data = {
    'Region': ['North', 'South', 'East', 'West', 'North', 'South', 'East', 'West'],
    'Sales': [150000, 120000, 180000, 130000, None, 140000, None, 120000],
    'Profit': [30000, 25000, 40000, None, 35000, 28000, None, 22000],
    'Category': ['Clothing', 'Electronics', 'Furniture', 'Clothing', 'Electronics', 'Clothing', 'Furniture', 'Electronics']
}
df = pd.DataFrame(data)
st.sidebar.header("Filter by Region")
selected_region = st.sidebar.multiselect("Select Region", options=df['Region'].unique(), default=df['Region'].unique())
# Filter data based on selection
if selected_region:
    filtered_df = df[df['Region'].isin(selected_region)]
else:
    filtered_df = df
# Handle missing values
st.header("📊 Raw Data")
st.write(filtered_df)
# Fill missing values with mean
filtered_df.fillna(filtered_df.mean(numeric_only=True), inplace=True)
st.subheader(" 📊 Data after handling missing values")
st.write(filtered_df)
st.sidebar.header("Filter by region")
region = st.sidebar.selectbox("Select a region", options=df['Region'].unique())
filter=df[df['Region'] == region]
total_sales = filter['Sales'].sum()
total_profit = filter['Profit'].sum()
col1, col2 = st.columns(2)
col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
st.subheader("Sales by Category")
cat_data = filter.groupby("Category")["Sales"].sum().reset_index()
fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(cat_data['Category'], cat_data['Sales'], color='skyblue')
ax.set_xlabel('Category')
ax.set_ylabel('Sales')
ax.set_title('Sales by Category')
st.pyplot(fig)
st.subheader("Profit Distribution")
fig2, ax2= plt.subplots(figsize=(8, 5))
ax2.pie(filter['Profit'], labels=filter['Category'], autopct='%1.1f%%', startangle=140)
ax2.set_title('Profit Distribution by Category')
st.pyplot(fig2)