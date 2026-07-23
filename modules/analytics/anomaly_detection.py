import pandas as pd


def detect_anomalies(df):

    numeric_columns = df.select_dtypes(include="number").columns

    results = []

    for column in numeric_columns:

        Q1 = df[column].quantile(0.25)
        Q3 = df[column].quantile(0.75)

        IQR = Q3 - Q1

        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR

        outliers = df[
            (df[column] < lower) |
            (df[column] > upper)
        ]

        results.append({

            "Column": column,

            "Outliers": len(outliers),

            "Lower Limit": round(lower,2),

            "Upper Limit": round(upper,2)

        })

    return pd.DataFrame(results)