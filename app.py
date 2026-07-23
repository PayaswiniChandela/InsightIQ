import streamlit as st
from modules.data_processing.loader import load_data
from modules.analytics.summary import generate_summary
from modules.intelligence.detector import detect_domain
from modules.intelligence.column_classifier import classify_columns
from modules.analytics.quality import data_quality_report
from modules.analytics.eda import correlation_matrix
from modules.visualization.charts import correlation_heatmap
from modules.analytics.insights import generate_business_insights
from modules.analytics.kpi_detector import detect_kpis
from modules.analytics.trend_analysis import analyze_trends
from modules.visualization.charts import trend_chart
from modules.analytics.anomaly_detection import detect_anomalies
from modules.analytics.recommendation_engine import generate_recommendations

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

    st.divider()

    st.header("🧩 Column Intelligence")

    column_df = classify_columns(df)

    st.dataframe(
        column_df,
        use_container_width=True
    )

    st.divider()

    st.header("🛡️ Data Quality Report")

    quality = data_quality_report(df)

    col1, col2 = st.columns(2)

    col1.metric(
        "Quality Score",
        f"{quality['Quality Score']}/100"
    )

    col1.metric(
        "Completeness",
        f"{quality['Completeness']}%"
    )

    col2.metric(
        "Missing Values",
        quality["Missing Values"]
    )

    col2.metric(
        "Duplicate Rows",
        quality["Duplicate Rows"]
    )

    if quality["Quality Score"] >= 90:
        st.success("Excellent dataset quality. Ready for analysis.")

    elif quality["Quality Score"] >= 70:
        st.warning("Dataset quality is acceptable. Minor cleaning recommended.")

    else:
        st.error("Poor dataset quality. Cleaning required before analysis.")

    st.divider()

    st.header("📈 Exploratory Data Analysis")

    corr = correlation_matrix(df)

    if corr is not None:
        fig = correlation_heatmap(corr)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Not enough numerical columns to generate a correlation heatmap.")

    st.divider()

    st.header("📋 Business Insights")

    insights_df = generate_business_insights(df)

    st.dataframe(
        insights_df,
        use_container_width=True
    )

    st.divider()

    st.header("📌 Key Performance Indicators")

    kpi_df = detect_kpis(df)

    if not kpi_df.empty:
        st.dataframe(kpi_df, use_container_width=True)
    else:
        st.info("No KPI columns detected.")

    st.divider()

    st.header("📈 Trend Analysis")

    trend_result = analyze_trends(df)

    if trend_result:

        trend_df, metric, date_column = trend_result

        fig = trend_chart(
            trend_df,
            date_column,
            metric
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info("No suitable date column found for trend analysis.")

    st.divider()

    st.header("🚨 Anomaly Detection")

    anomaly_df = detect_anomalies(df)

    st.dataframe(
        anomaly_df,
        use_container_width=True
    )

    st.divider()

    st.header("💡 Recommendations")

    recommendations = generate_recommendations(
        quality,
        anomaly_df
    )

    for recommendation in recommendations:
        st.write(recommendation)