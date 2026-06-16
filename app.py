import streamlit as st
import pandas as pd

# Load Data
df = pd.read_csv("Learner_Profile_Final.csv")

st.title("EduPro Learner Segmentation Dashboard")

# Show Dataset
st.subheader("Learner Profiles")
st.dataframe(df.head())

# Select Learner
user = st.selectbox(
    "Select User",
    df['UserID']
)

selected = df[df['UserID'] == user]

st.subheader("Learner Details")
st.write(selected)

# Segment Distribution
st.subheader("Learner Segments")

segment_counts = df['Segment'].value_counts()

st.bar_chart(segment_counts)