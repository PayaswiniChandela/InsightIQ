def generate_recommendations(quality, anomaly_df):

    recommendations = []

    # Quality Score
    if quality["Quality Score"] < 70:
        recommendations.append(
            "🔴 Dataset quality is poor. Perform data cleaning before analysis."
        )

    elif quality["Quality Score"] < 90:
        recommendations.append(
            "🟡 Dataset quality is acceptable. Minor cleaning is recommended."
        )

    else:
        recommendations.append(
            "🟢 Dataset quality is excellent. Suitable for analysis."
        )

    # Missing Values
    if quality["Missing Values"] > 0:
        recommendations.append(
            "⚠ Missing values detected. Consider filling or removing them."
        )

    # Duplicate Rows
    if quality["Duplicate Rows"] > 0:
        recommendations.append(
            "⚠ Duplicate rows detected. Remove duplicates to avoid biased analysis."
        )

    # Outliers
    total_outliers = anomaly_df["Outliers"].sum()

    if total_outliers > 0:
        recommendations.append(
            f"📈 {total_outliers} potential outliers detected. Review these values before building ML models."
        )

    return recommendations