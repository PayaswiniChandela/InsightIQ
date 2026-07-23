import pandas as pd


def classify_columns(df):

    column_info = []

    for column in df.columns:

        column_lower = column.lower()

        # Identifier
        if "id" in column_lower:
            column_type = "🆔 Identifier"

        # Date
        elif "date" in column_lower or "time" in column_lower:
            column_type = "📅 Date"

        # Business Metrics
        elif any(keyword in column_lower for keyword in
                 ["sales", "profit", "revenue", "cost", "price"]):
            column_type = "💰 Business Metric"

        # Geographic
        elif any(keyword in column_lower for keyword in
                 ["country", "city", "region", "state"]):
            column_type = "🌍 Geographic"

        # Numerical
        elif pd.api.types.is_numeric_dtype(df[column]):
            column_type = "🔢 Numerical"

        # Category
        else:
            column_type = "🏷 Category"

        column_info.append({

            "Column": column,

            "Detected Type": column_type

        })

    return pd.DataFrame(column_info)