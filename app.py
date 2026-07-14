import streamlit as st
from modules.data_processing.loader import load_data
from modules.analytics.summary import generate_summary
from modules.intelligence.detector import detect_domain

st.set_page_config(
    page_title="InsightIQ",
    layout="wide"
)

st.title("📊 InsightIQ")
st.subheader("AI Business Intelligence Copilot")

uploaded_file = st.file_uploader(
    "Upload your CSV dataset",
    type=["csv"]
)

if uploaded_file is not None:

    df = load_data(uploaded_file)

    st.success("Dataset uploaded successfully!")

    st.write("### Dataset Preview")

    st.dataframe(df.head())

    summary = generate_summary(df)

    st.write("## Dataset Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("Rows", summary["Rows"])
    col1.metric("Columns", summary["Columns"])

    col2.metric("Missing Values", summary["Missing Values"])
    col2.metric("Duplicate Rows", summary["Duplicate Rows"])

    col3.metric("Numerical Columns", summary["Numerical Columns"])
    col3.metric("Categorical Columns", summary["Categorical Columns"])

    domain, confidence, scores = detect_domain(df)

    st.divider()

    st.header("🧠 Dataset Intelligence")

    st.success(f"Detected Domain: {domain}")

    st.metric("Confidence", f"{confidence}%")

    with st.expander("View Domain Scores"):
        st.json(scores)