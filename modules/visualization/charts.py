import plotly.express as px


def correlation_heatmap(corr_matrix):

    fig = px.imshow(
        corr_matrix,
        text_auto=True,
        color_continuous_scale="Blues",
        title="Correlation Heatmap"
    )

    return fig

def trend_chart(trend_df, x_column, y_column):

    fig = px.line(
        trend_df,
        x=x_column,
        y=y_column,
        markers=True,
        title=f"{y_column} Trend"
    )

    return fig