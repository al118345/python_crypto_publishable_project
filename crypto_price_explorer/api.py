from __future__ import annotations

from typing import Any

import pandas as pd
import requests
import streamlit as st

from crypto_price_explorer.config import COINGECKO_BASE_URL

TIMEOUT_SECONDS = 20


@st.cache_data(ttl=300)
def fetch_current_price(coin_id: str) -> dict[str, float]:
    url = f"{COINGECKO_BASE_URL}/simple/price"
    params = {
        "ids": coin_id,
        "vs_currencies": "eur,usd",
    }
    response = requests.get(url, params=params, timeout=TIMEOUT_SECONDS)
    response.raise_for_status()
    data = response.json()

    if coin_id not in data:
        raise ValueError(f"No se encontró precio para la moneda '{coin_id}'.")

    return {
        "eur": float(data[coin_id].get("eur", 0.0)),
        "usd": float(data[coin_id].get("usd", 0.0)),
    }


@st.cache_data(ttl=300)
def fetch_historical_market_chart(coin_id: str, days: int) -> pd.DataFrame:
    url = f"{COINGECKO_BASE_URL}/coins/{coin_id}/market_chart"
    params = {
        "vs_currency": "usd",
        "days": days,
        "interval": "daily" if days > 90 else "hourly",
    }
    response = requests.get(url, params=params, timeout=TIMEOUT_SECONDS)
    response.raise_for_status()
    data = response.json()

    prices: list[list[Any]] = data.get("prices", [])
    if not prices:
        return pd.DataFrame(columns=["timestamp", "price"])

    df = pd.DataFrame(prices, columns=["timestamp_ms", "price"])
    df["timestamp"] = pd.to_datetime(df["timestamp_ms"], unit="ms")
    df = df[["timestamp", "price"]]
    return df
