from __future__ import annotations

import pandas as pd
import plotly.express as px


def build_price_chart(df: pd.DataFrame, label: str):
    if df.empty:
        return px.line(title=f"No hay datos para {label}")

    chart_df = df.copy()
    chart_df["timestamp"] = pd.to_datetime(chart_df["timestamp"])

    fig = px.line(
        chart_df,
        x="timestamp",
        y="price",
        title=f"Evolución del precio de {label}",
        labels={"timestamp": "Fecha", "price": "Precio (USD)"},
    )
    fig.update_layout(margin=dict(l=20, r=20, t=60, b=20))
    return fig
