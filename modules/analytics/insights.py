import pandas as pd


def generate_business_insights(df):

    insights = []

    numeric_columns = df.select_dtypes(include="number").columns

    # Basic statistics
    for column in numeric_columns:

        insights.append({
            "Metric": column,
            "Total": round(df[column].sum(), 2),
            "Average": round(df[column].mean(), 2),
            "Maximum": round(df[column].max(), 2),
            "Minimum": round(df[column].min(), 2)
        })

    return pd.DataFrame(insights)