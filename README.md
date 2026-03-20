# Crypto Price Explorer

Aplicación en Python lista para publicar para consultar:

- precio actual de una criptomoneda
- evolución en un rango de fechas
- gráfica histórica simple
- métricas básicas de mercado

La app está pensada para ser desplegada fácilmente en **Streamlit Community Cloud**, Render o cualquier VPS con Python.

## Requisitos

- Python **3.11 o superior**

## Instalación local

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Qué hace

1. Permite elegir una criptomoneda de una lista común.
2. Obtiene el precio actual desde CoinGecko.
3. Descarga datos históricos por número de días.
4. Muestra una gráfica interactiva.
5. Permite descargar los datos en CSV.

## Publicación rápida

### Opción 1: Streamlit Community Cloud

1. Sube el proyecto a GitHub.
2. En Streamlit Community Cloud crea una nueva app.
3. Selecciona este repositorio.
4. Usa `app.py` como punto de entrada.

### Opción 2: VPS propio

```bash
pip install -r requirements.txt
streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```

## Estructura

```text
app.py
requirements.txt
runtime.txt
crypto_price_explorer/
  __init__.py
  api.py
  charts.py
  config.py
```

## Ejemplo de uso relacionado

Si quieres ver un caso de uso más orientado a comparación entre exchanges y arbitraje, puedes ver este ejemplo:

- https://1938.com.es/consultar-par-cripto
