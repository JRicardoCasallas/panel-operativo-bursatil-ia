import numpy as np
import yfinance as yf

def calcular_niveles_activo(ticker_actual):
    """Descarga los datos del activo y calcula soporte, objetivo y resistencia."""
    activo = yf.Ticker(ticker_actual)
    historial = activo.history(period="1mo")
    
    if historial.empty or len(historial) < 15:
        raise ValueError(f"No hay suficientes datos disponibles para {ticker_actual}.")

    precios = historial['Close'].values
    precio_actual = precios[-1]
    
    y = precios[1:]
    x = precios[:-1]
    pendiente, intercepto = np.polyfit(x, y, 1)
    
    precio_proyectado = (pendiente * precio_actual) + intercepto
    volatilidad_historica = np.std(precios)
    margen = volatilidad_historica * 1.15
    
    banda_inferior = precio_proyectado - margen
    banda_superior = precio_proyectado + margen

    # Definir alerta visual
    if precio_actual <= banda_inferior:
        texto_alerta = "🟢 ¡SEÑAL ACTIVA: COMPRA (LONG) EN SOPORTE!"
        color_fondo = "#d4edda"
        color_texto = "#155724"
    elif precio_actual >= banda_superior:
        texto_alerta = "🔴 ¡SEÑAL ACTIVA: VENDE (SHORT / TOMAR GANANCIAS)!"
        color_fondo = "#f8d7da"
        color_texto = "#721c24"
    else:
        texto_alerta = "🟡 ZONA NEUTRA: ESPERAR (Precio en rango medio)"
        color_fondo = "#fff3cd"
        color_texto = "#856404"

    return {
        "precio_actual": precio_actual,
        "soporte": f"{banda_inferior:.2f}",
        "objetivo": f"{precio_proyectado:.2f}",
        "resistencia": f"{banda_superior:.2f}",
        "alerta": texto_alerta,
        "bg": color_fondo,
        "fg": color_texto
    }