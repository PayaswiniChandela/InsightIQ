import pandas as pd

KPI_KEYWORDS = [
    "sales",
    "revenue",
    "profit",
    "quantity",
    "cost",
    "price",
    "income",
    "expense",
    "discount",
    "margin"
]


def detect_kpis(df):

    kpis = []

    for column in df.columns:

        col = column.lower()

        if any(keyword in col for keyword in KPI_KEYWORDS):

            kpis.append({
                "KPI": column,
                "Data Type": str(df[column].dtype),
                "Average": round(df[column].mean(), 2),
                "Maximum": round(df[column].max(), 2),
                "Minimum": round(df[column].min(), 2)
            })

    return pd.DataFrame(kpis)