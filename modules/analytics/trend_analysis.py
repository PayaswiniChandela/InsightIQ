import pandas as pd


def analyze_trends(df):

    # Find date columns
    date_columns = [
        col for col in df.columns
        if "date" in col.lower()
    ]

    if not date_columns:
        return None

    date_column = date_columns[0]

    df[date_column] = pd.to_datetime(df[date_column])

    numeric_columns = df.select_dtypes(include="number").columns

    if len(numeric_columns) == 0:
        return None

    metric = numeric_columns[0]

    trend = (
        df
        .groupby(df[date_column].dt.to_period("M"))[metric]
        .sum()
        .reset_index()
    )

    trend[date_column] = trend[date_column].astype(str)

    return trend, metric, date_column