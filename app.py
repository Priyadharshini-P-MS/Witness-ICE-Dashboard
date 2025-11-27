import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Witness Archive Dashboard", layout="wide")

st.title("📊 Witness Archive – ICE in Chicago Emotion Dashboard")

# ===========================
# LOAD DATA
# ===========================
@st.cache_data
def load_data():
    # Make sure the file name matches what is in your repo
    df = pd.read_csv("corpus300.csv")

    # Clean column names (remove spaces, keep consistent)
    df.columns = [c.strip() for c in df.columns]

    # DEBUG: show columns in the app so we can see what's there
    st.write("Available columns in dataset:", list(df.columns))

    # If there is no 'emotion' column but there is 'emotion_label', rename it
    if "emotion" not in df.columns and "emotion_label" in df.columns:
        df = df.rename(columns={"emotion_label": "emotion"})

    # Same for source if needed (optional safety)
    if "source" not in df.columns and "source_name" in df.columns:
        df = df.rename(columns={"source_name": "source"})

    return df

df = load_data()

# If emotion column still missing, stop app with clear message
if "emotion" not in df.columns:
    st.error("❌ Could not find an 'emotion' column in the data (even after renaming). "
             "Check that your CSV has a column named 'emotion' or 'emotion_label'.")
    st.stop()

st.success(f"✅ Loaded {len(df)} articles from dataset.")

# ===========================
# EMOTION DISTRIBUTION
# ===========================
st.header("Emotion Distribution (All Articles)")

emotion_counts = df["emotion"].value_counts().reset_index()
emotion_counts.columns = ["emotion", "count"]

fig = px.bar(
    emotion_counts,
    x="emotion",
    y="count",
    title="Emotion Counts Across All Articles",
    color="emotion",
)
st.plotly_chart(fig, use_container_width=True)

# ===========================
# SOURCES
# ===========================
if "source" in df.columns:
    st.header("Sources & Publications")

    source_counts = df["source"].value_counts().reset_index()
    source_counts.columns = ["source", "count"]

    fig2 = px.pie(
        source_counts,
        names="source",
        values="count",
        title="Articles by Source",
    )
    st.plotly_chart(fig2, use_container_width=True)
else:
    st.warning("No 'source' column found to show source breakdown.")

# ===========================
# URL TABLE
# ===========================
cols_to_show = [c for c in ["title", "date_published", "source", "url", "emotion"] if c in df.columns]

st.header("All Article Records")
st.dataframe(
    df[cols_to_show],
    use_container_width=True,
    height=500
)
