import pandas as pd


def data_quality_report(df):

    missing = int(df.isnull().sum().sum())

    duplicates = int(df.duplicated().sum())

    total_cells = df.shape[0] * df.shape[1]

    filled_cells = total_cells - missing

    completeness = round((filled_cells / total_cells) * 100, 2)

    score = 100

    score -= min(missing, 20)

    score -= min(duplicates * 2, 20)

    score = max(score, 0)

    return {

        "Missing Values": missing,

        "Duplicate Rows": duplicates,

        "Completeness": completeness,

        "Quality Score": score

    }