from google import genai

# --- CONFIGURACIÓN DE LA IA ---
# Recomendación: En producción, usa variables de entorno para la API Key
API_KEY = "PEGA_TU_API_KEY_AQUI"
client = genai.Client(api_key=API_KEY)

# --- LISTA DE ACTIVOS ---
OPCIONES_ACTIVOS = [
    "SPY - S&P 500 ETF",
    "QQQ - Nasdaq 100 ETF",
    "AAPL - Apple Inc.",
    "EC - Ecopetrol S.A.",
    "GC=F - Oro (Gold Futures)"
]

EXCHANGE_MAP = {
    "SPY": "AMEX%3ASPY",
    "QQQ": "NASDAQ%3AQQQ",
    "AAPL": "NASDAQ%3AAAPL",
    "EC": "NYSE%3AEC",
    "GC=F": "OANDA%3AXAUUSD"
}