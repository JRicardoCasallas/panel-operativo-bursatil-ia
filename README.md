# Panel Operativo Pro con Agente IA

Este proyecto es una aplicación de escritorio desarrollada en Python que funciona como un **asistente de trading en tiempo real**. El sistema integra análisis técnico automatizado con inteligencia artificial para ayudar a los operadores a identificar oportunidades en el mercado bursátil.

## 🚀 ¿Para qué sirve este sistema?
## 🖼️ Vista Previa de la Interfaz
![Interfaz del Panel Operativo](./assets/panel.png)

El **Panel Operativo Pro** permite a los usuarios:
* **Analizar Activos en Tiempo Real:** Descarga automáticamente datos financieros actualizados utilizando `yfinance` para activos seleccionados (como SPY, QQQ, AAPL, Ecopetrol, etc.).
* **Calcular Niveles Técnicos:** Utiliza algoritmos de regresión lineal (`numpy`) para calcular dinámicamente zonas de soporte, resistencia y precios proyectados basados en la volatilidad histórica del activo.
* **Alertas Visuales:** Clasifica el estado del mercado (Compra, Venta o Neutral) y muestra visualmente estas zonas con una interfaz intuitiva.
* **Asistencia por IA:** Cuenta con un agente experto impulsado por **Google Gemini (Gemini-3.5-flash)**. Este agente recibe los datos calculados (soporte, resistencia, precio actual) y genera consejos de gestión de riesgo y recomendaciones tácticas personalizadas, proporcionando una segunda opinión profesional en segundos.
* **Integración de Herramientas:** Ofrece acceso directo a plataformas de análisis como TradingView, Yahoo Finance y mapas de calor para complementar la toma de decisiones.

## 🛠️ Tecnologías Utilizadas

* **Lenguaje:** Python
* **Interfaz Gráfica:** `tkinter`
* **Análisis de Datos:** `yfinance` (obtención de datos), `numpy` (cálculos estadísticos y proyecciones)
* **Inteligencia Artificial:** SDK de Google Generative AI (`google-genai`)
* **Utilidades:** `webbrowser` (navegación integrada), `ttk` (estilos de widgets)

## 📋 Cómo Ejecutarlo

1. **Requisitos:** Asegúrate de tener instalado Python y las librerías necesarias:
   ```bash
   pip install yfinance numpy google-genai# Panel Operativo Pro con Agente IA

Este proyecto es una aplicación de escritorio desarrollada en Python que funciona como un **asistente de trading en tiempo real**. El sistema integra análisis técnico automatizado con inteligencia artificial para ayudar a los operadores a identificar oportunidades en el mercado bursátil.

## 🚀 ¿Para qué sirve este sistema?

El **Panel Operativo Pro** permite a los usuarios:
* **Analizar Activos en Tiempo Real:** Descarga automáticamente datos financieros actualizados utilizando `yfinance` para activos seleccionados (como SPY, QQQ, AAPL, Ecopetrol, etc.).
* **Calcular Niveles Técnicos:** Utiliza algoritmos de regresión lineal (`numpy`) para calcular dinámicamente zonas de soporte, resistencia y precios proyectados basados en la volatilidad histórica del activo.
* **Alertas Visuales:** Clasifica el estado del mercado (Compra, Venta o Neutral) y muestra visualmente estas zonas con una interfaz intuitiva.
* **Asistencia por IA:** Cuenta con un agente experto impulsado por **Google Gemini (Gemini-3.5-flash)**. Este agente recibe los datos calculados (soporte, resistencia, precio actual) y genera consejos de gestión de riesgo y recomendaciones tácticas personalizadas, proporcionando una segunda opinión profesional en segundos.
* **Integración de Herramientas:** Ofrece acceso directo a plataformas de análisis como TradingView, Yahoo Finance y mapas de calor para complementar la toma de decisiones.

## 🛠️ Tecnologías Utilizadas

* **Lenguaje:** Python
* **Interfaz Gráfica:** `tkinter`
* **Análisis de Datos:** `yfinance` (obtención de datos), `numpy` (cálculos estadísticos y proyecciones)
* **Inteligencia Artificial:** SDK de Google Generative AI (`google-genai`)
* **Utilidades:** `webbrowser` (navegación integrada), `ttk` (estilos de widgets)

## 📋 Cómo Ejecutarlo

1. **Requisitos:** Asegúrate de tener instalado Python y las librerías necesarias:
   ```bash
   pip install yfinance numpy google-genai
   ---

### 📚 Documentación Técnica
Si deseas profundizar en la arquitectura, la lógica de cálculo y la integración con inteligencia artificial, puedes consultar la guía completa:
* 👉 **[Descargar / Leer Guía Explicativa en PDF](./docs/guia_explicativa.pdf)**
