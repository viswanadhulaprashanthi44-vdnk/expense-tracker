import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
st.title("Student Performance Dashboard")
#Sample data
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Math': [85, 90, 95, 80, 88],
    'Science': [80, 85, 90, None, 92],
    'English': [None, 82, 88, 85, 90]
}
df = pd.DataFrame(data)
#Handle missing values (if any)
st.header("Raw Data")
st.write(df)
#Fill missing values with mean
df.fillna(df.mean(numeric_only=True), inplace=True)
st.subheader("Data after handling missing values")
st.write(df)
df['Total'] = df['Math'] + df['Science'] + df['English']
df['Average'] = df['Total'] / 3
st.subheader("Data with Total and Average Scores")
st.write(df)
topper=df.loc[df['Average'].idxmax()]
st.success(f"Topper: {topper['Name']} with Average Score: {topper['Average']:.2f}")
st.subheader("Total Marks Score Distribution")
plt.figure(figsize=(10,6))
plt.bar(df['Name'], df['Total'], color='skyblue')
plt.xlabel('Name')
plt.ylabel('Total Marks')
plt.title('Total Marks of Students')
st.pyplot(fig=plt)