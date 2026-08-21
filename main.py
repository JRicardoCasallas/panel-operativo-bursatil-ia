import tkinter as tk
from tkinter import messagebox, ttk
import webbrowser
from config import client, OPCIONES_ACTIVOS, EXCHANGE_MAP
from analisis import calcular_niveles_activo

# --- VARIABLES GLOBALES DE ESTADO ---
ticker_actual = "SPY"
precio_actual_global = 0.0
val_soporte_str = "---"
val_objetivo_str = "---"
val_resistencia_str = "---"

def consultar_agent_ia():
    global precio_actual_global, ticker_actual, val_soporte_str, val_resistencia_str
    try:
        if precio_actual_global == 0.0:
            messagebox.showwarning("Aviso", "Primero debes ejecutar el análisis del activo.")
            return
        
        prompt = f"""
        Eres un agente de trading experto. Analiza este activo: {ticker_actual}.
        Precio actual: {precio_actual_global} USD.
        Soporte calculado: {val_soporte_str}, Resistencia calculada: {val_resistencia_str}.
        Basado en estos niveles, dame un consejo rápido de gestión de riesgo y una recomendación táctica (compra, venta o espera). 
        Sé directo y profesional (máximo 60 palabras).
        """
        
        etiqueta_estado.config(text="🤖 El Agente está analizando el mercado...")
        ventana.update()
        
        response = client.models.generate_content(
            model='gemini-3.5-flash',
            contents=prompt,
        )
        
        messagebox.showinfo(f"Análisis del Agente IA - {ticker_actual}", response.text)
        etiqueta_estado.config(text="✨ Análisis de IA completado con éxito.")
        
    except Exception as e:
        messagebox.showerror("Error IA", f"No se pudo conectar con el agente:\n{str(e)}")
        etiqueta_estado.config(text="❌ Error en la consulta con la IA.")

def ejecutar_analisis():
    global precio_actual_global, ticker_actual, val_soporte_str, val_objetivo_str, val_resistencia_str
    try:
        seleccion = combo_activos.get()
        ticker_actual = seleccion.split(" - ")[0]
        
        etiqueta_estado.config(text=f"🔄 Descargando datos y calculando para {ticker_actual}...")
        ventana.update()
        
        datos = calcular_niveles_activo(ticker_actual)
        
        precio_actual_global = datos["precio_actual"]
        val_soporte_str = datos["soporte"]
        val_objetivo_str = datos["objetivo"]
        val_resistencia_str = datos["resistencia"]

        lbl_val_soporte.config(text=val_soporte_str)
        lbl_val_objetivo.config(text=val_objetivo_str)
        lbl_val_resistencia.config(text=val_resistencia_str)
        
        tarjeta_alerta.config(bg=datos["bg"])
        lbl_alerta.config(text=datos["alerta"], bg=datos["bg"], fg=datos["fg"])
        
        lbl_info_actual.config(text=f"Activo: {ticker_actual} | Precio actual: {precio_actual_global:.2f} USD", fg="#0056b3")
        etiqueta_estado.config(text=f"✨ ¡Análisis completado para {ticker_actual}!")

    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un error inesperado:\n{str(e)}")
        etiqueta_estado.config(text="❌ Error en la ejecución.")

def copiar_al_portapapeles(texto):
    ventana.clipboard_clear()
    ventana.clipboard_append(texto)
    etiqueta_estado.config(text=f"📋 ¡Copiado al portapapeles: {texto}!")

def abrir_yahoo():
    webbrowser.open(f"https://finance.yahoo.com/quote/{ticker_actual}")

def abrir_tradingview():
    simbolo_tv = EXCHANGE_MAP.get(ticker_actual, ticker_actual)
    webbrowser.open(f"https://www.tradingview.com/chart/89Pcqy91/?symbol={simbolo_tv}")

def abrir_mapa_calor():
    webbrowser.open("https://www.tradingview.com/heatmap/stock/")

# --- SETUP DE LA INTERFAZ ---
ventana = tk.Tk()
ventana.title("Panel Operativo Pro con Agente IA")
ventana.geometry("560x820")
ventana.config(bg="#f4f6f9")

titulo = tk.Label(ventana, text="📊 Panel Operativo Pro & Agente IA", font=("Arial", 14, "bold"), bg="#f4f6f9", fg="#333333")
titulo.pack(pady=10)

marco_selector = tk.Frame(ventana, bg="#f4f6f9")
marco_selector.pack(pady=5)

tk.Label(marco_selector, text="Selecciona Activo:", font=("Arial", 10, "bold"), bg="#f4f6f9", fg="#333333").pack(side="left", padx=5)

combo_activos = ttk.Combobox(marco_selector, values=OPCIONES_ACTIVOS, font=("Arial", 10), width=26, state="readonly")
combo_activos.set(OPCIONES_ACTIVOS[0])
combo_activos.pack(side="left", padx=5)

boton_analizar = tk.Button(ventana, text="🚀 Obtener Niveles y Alerta en Tiempo Real", font=("Arial", 11, "bold"), bg="#007bff", fg="white", padx=15, pady=6, relief="flat", command=ejecutar_analisis)
boton_analizar.pack(pady=8)

marco_links = tk.Frame(ventana, bg="#f4f6f9")
marco_links.pack(pady=5)

tk.Button(marco_links, text="Yahoo Finance", font=("Arial", 8, "bold"), bg="#6c757d", fg="white", padx=6, relief="flat", command=abrir_yahoo).pack(side="left", padx=3)
tk.Button(marco_links, text="📈 Mi TradingView", font=("Arial", 8, "bold"), bg="#1e222d", fg="white", padx=6, relief="flat", command=abrir_tradingview).pack(side="left", padx=3)
tk.Button(marco_links, text="🗺️ Mapa de Calor", font=("Arial", 8, "bold"), bg="#28a745", fg="white", padx=6, relief="flat", command=abrir_mapa_calor).pack(side="left", padx=3)
tk.Button(marco_links, text="🤖 Consultar Agente IA", font=("Arial", 8, "bold"), bg="#6f42c1", fg="white", padx=6, relief="flat", command=consultar_agent_ia).pack(side="left", padx=3)

etiqueta_estado = tk.Label(ventana, text="Selecciona un activo y presiona calcular...", font=("Arial", 9), bg="#f4f6f9", fg="#666666")
etiqueta_estado.pack(pady=2)

lbl_info_actual = tk.Label(ventana, text="", font=("Arial", 9, "bold"), bg="#f4f6f9", fg="#0056b3")
lbl_info_actual.pack(pady=2)

tarjeta_alerta = tk.Frame(ventana, bg="#e2e3e5", bd=2, relief="solid", padx=10, pady=10)
tarjeta_alerta.pack(pady=8, fill="x", padx=20)
tk.Label(tarjeta_alerta, text="🚨 ALERTA DE OPERACIÓN EN VIVO:", font=("Arial", 9, "bold"), bg=tarjeta_alerta.cget("bg"), fg="#333333").pack(anchor="w")
lbl_alerta = tk.Label(tarjeta_alerta, text="Esperando análisis...", font=("Arial", 11, "bold"), bg=tarjeta_alerta.cget("bg"), fg="#333333")
lbl_alerta.pack(anchor="w", pady=3)

marco_tarjetas = tk.Frame(ventana, bg="#f4f6f9")
marco_tarjetas.pack(pady=5, fill="x", padx=20)

# Tarjeta Soporte
tarjeta_soporte = tk.Frame(marco_tarjetas, bg="#e8f5e9", bd=1, relief="solid", padx=10, pady=6)
tarjeta_soporte.pack(fill="x", pady=4)
tk.Label(tarjeta_soporte, text="🟢 ZONA DE SOPORTE (Ideal para Compras / Long)", font=("Arial", 8, "bold"), bg="#e8f5e9", fg="#2e7d32").pack(anchor="w")
fila_soporte = tk.Frame(tarjeta_soporte, bg="#e8f5e9")
fila_soporte.pack(fill="x", pady=2)
lbl_val_soporte = tk.Label(fila_soporte, text="---", font=("Consolas", 14, "bold"), bg="#e8f5e9", fg="#1b5e20")
lbl_val_soporte.pack(side="left")
tk.Button(fila_soporte, text="📋 Copiar", font=("Arial", 8, "bold"), bg="#2e7d32", fg="white", relief="flat", command=lambda: copiar_al_portapapeles(val_soporte_str)).pack(side="right")

# Tarjeta Objetivo
tarjeta_objetivo = tk.Frame(marco_tarjetas, bg="#e3f2fd", bd=1, relief="solid", padx=10, pady=6)
tarjeta_objetivo.pack(fill="x", pady=4)
tk.Label(tarjeta_objetivo, text="🔵 TENDENCIA PROYECTADA (Precio Objetivo)", font=("Arial", 8, "bold"), bg="#e3f2fd", fg="#1565c0").pack(anchor="w")
fila_objetivo = tk.Frame(tarjeta_objetivo, bg="#e3f2fd")
fila_objetivo.pack(fill="x", pady=2)
lbl_val_objetivo = tk.Label(fila_objetivo, text="---", font=("Consolas", 14, "bold"), bg="#e3f2fd", fg="#0d47a1")
lbl_val_objetivo.pack(side="left")
tk.Button(fila_objetivo, text="📋 Copiar", font=("Arial", 8, "bold"), bg="#1565c0", fg="white", relief="flat", command=lambda: copiar_al_portapapeles(val_objetivo_str)).pack(side="right")

# Tarjeta Resistencia
tarjeta_resistencia = tk.Frame(marco_tarjetas, bg="#ffebee", bd=1, relief="solid", padx=10, pady=6)
tarjeta_resistencia.pack(fill="x", pady=4)
tk.Label(tarjeta_resistencia, text="🔴 ZONA DE RESISTENCIA (Ideal para Ventas / Short)", font=("Arial", 8, "bold"), bg="#ffebee", fg="#c62828").pack(anchor="w")
fila_resistencia = tk.Frame(tarjeta_resistencia, bg="#ffebee")
fila_resistencia.pack(fill="x", pady=2)
lbl_val_resistencia = tk.Label(fila_resistencia, text="---", font=("Consolas", 14, "bold"), bg="#ffebee", fg="#b71c1c")
lbl_val_resistencia.pack(side="left")
tk.Button(fila_resistencia, text="📋 Copiar", font=("Arial", 8, "bold"), bg="#c62828", fg="white", relief="flat", command=lambda: copiar_al_portapapeles(val_resistencia_str)).pack(side="right")

ventana.mainloop()