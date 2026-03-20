from __future__ import annotations

from datetime import date

import pandas as pd
import streamlit as st

from crypto_price_explorer.api import (
    fetch_current_price,
    fetch_historical_market_chart,
)
from crypto_price_explorer.charts import build_price_chart
from crypto_price_explorer.config import CRYPTO_OPTIONS, DEFAULT_COIN_ID

st.set_page_config(
    page_title="Crypto Price Explorer",
    page_icon="📈",
    layout="wide",
)

st.title("📈 Crypto Price Explorer")
st.caption(
    "Consulta precio actual, evolución histórica y una gráfica simple de criptomonedas con Python."
)

with st.container(border=True):
    st.subheader("Qué hace esta aplicación")
    st.write(
        "Esta app obtiene datos públicos del mercado cripto y permite analizar el precio actual, "
        "su evolución reciente y descargar los datos históricos para seguir trabajando con ellos."
    )
    st.markdown(
        "Caso de uso relacionado: [comparación entre exchanges y arbitraje](https://1938.com.es/consultar-par-cripto)"
    )

left, right = st.columns([1, 1])

with left:
    selected_label = st.selectbox(
        "Criptomoneda",
        options=list(CRYPTO_OPTIONS.keys()),
        index=list(CRYPTO_OPTIONS.values()).index(DEFAULT_COIN_ID),
    )
    coin_id = CRYPTO_OPTIONS[selected_label]

with right:
    days = st.selectbox(
        "Rango histórico",
        options=[7, 14, 30, 90, 180, 365],
        index=2,
    )

if st.button("Actualizar datos", use_container_width=True):
    st.cache_data.clear()

try:
    current = fetch_current_price(coin_id)
    hist_df = fetch_historical_market_chart(coin_id, days=days)
except Exception as exc:
    st.error(f"No se han podido obtener los datos: {exc}")
    st.stop()

metric1, metric2, metric3, metric4 = st.columns(4)

with metric1:
    st.metric("Precio actual (EUR)", f"€ {current['eur']:,.2f}")
with metric2:
    st.metric("Precio actual (USD)", f"$ {current['usd']:,.2f}")
with metric3:
    if not hist_df.empty:
        delta = hist_df["price"].iloc[-1] - hist_df["price"].iloc[0]
        st.metric("Variación del rango", f"{delta:,.2f}")
    else:
        st.metric("Variación del rango", "—")
with metric4:
    if not hist_df.empty:
        pct = ((hist_df["price"].iloc[-1] / hist_df["price"].iloc[0]) - 1) * 100
        st.metric("Cambio porcentual", f"{pct:,.2f}%")
    else:
        st.metric("Cambio porcentual", "—")

st.divider()

chart_col, info_col = st.columns([2, 1])

with chart_col:
    st.subheader("Evolución del precio")
    st.plotly_chart(build_price_chart(hist_df, selected_label), use_container_width=True)

with info_col:
    st.subheader("Resumen")
    if not hist_df.empty:
        st.write(f"Periodo analizado: últimos **{days} días**.")
        st.write(f"Máximo: **{hist_df['price'].max():,.2f}**")
        st.write(f"Mínimo: **{hist_df['price'].min():,.2f}**")
        st.write(f"Media: **{hist_df['price'].mean():,.2f}**")
        st.write(f"Última fecha: **{pd.to_datetime(hist_df['timestamp']).max().date()}**")
    else:
        st.info("No hay datos históricos para mostrar.")

st.divider()
st.subheader("Datos históricos")

if not hist_df.empty:
    display_df = hist_df.copy()
    display_df["timestamp"] = pd.to_datetime(display_df["timestamp"])
    st.dataframe(display_df, use_container_width=True)

    csv_bytes = display_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Descargar CSV",
        data=csv_bytes,
        file_name=f"{coin_id}_{days}_dias.csv",
        mime="text/csv",
    )
else:
    st.warning("No se han encontrado datos históricos.")

with st.expander("Cómo funciona en Python"):
    st.code(
        """from crypto_price_explorer.api import fetch_current_price, fetch_historical_market_chart

current = fetch_current_price('bitcoin')
history = fetch_historical_market_chart('bitcoin', days=30)
print(current)
print(history.head())
""",
        language="python",
    )
