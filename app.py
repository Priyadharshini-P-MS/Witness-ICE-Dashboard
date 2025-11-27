import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Witness Archive Dashboard", layout="wide")

st.title("📊 Witness Archive – ICE in Chicago Emotion Dashboard")

@st.cache_data
def load_data():
    return pd.read_csv("corpus300.csv")

df = load_data()
st.success(f"Loaded {len(df)} articles from dataset.")

st.header("Emotion Distribution (All 300 Articles)")
emotion_counts = df["emotion"].value_counts().reset_index()
emotion_counts.columns = ["emotion", "count"]
fig = px.bar(emotion_counts, x="emotion", y="count", color="emotion")
st.plotly_chart(fig, use_container_width=True)

st.header("Sources & Publications")
source_counts = df["source"].value_counts().reset_index()
source_counts.columns = ["source", "count"]
fig2 = px.pie(source_counts, names="source", values="count")
st.plotly_chart(fig2, use_container_width=True)

st.header("All Article URLs (300 Records)")
st.dataframe(df[["title","date_published","source","url","emotion"]], use_container_width=True, height=500)
