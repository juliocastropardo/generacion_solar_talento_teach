"""
Aplicación Web para Predicción de Energía Solar Fotovoltaica
Versión alternativa usando Gradio
"""

import gradio as gr
import pandas as pd
import numpy as np
import joblib
import os
from datetime import datetime, date

# Cargar el modelo y el escalador
def load_model():
    """Cargar el modelo y el escalador desde archivos"""
    try:
        # Intentar cargar desde la carpeta modelos relativa
        model_path = os.path.join('..', 'modelos', 'mejor_modelo.pkl')
        scaler_path = os.path.join('..', 'modelos', 'scaler.pkl')
        
        # Si no existe, intentar desde la ruta absoluta
        if not os.path.exists(model_path):
            model_path = os.path.join('modelos', 'mejor_modelo.pkl')
            scaler_path = os.path.join('modelos', 'scaler.pkl')
        
        modelo = joblib.load(model_path)
        scaler = joblib.load(scaler_path)
        return modelo, scaler
    except Exception as e:
        print(f"Error al cargar el modelo: {e}")
        return None, None

# Cargar modelo
modelo, scaler = load_model()

# Función para realizar la predicción
def predecir_energia(ghi, dni, dif, temp_ambiente, velocidad_viento,
                     humedad, cobertura_nubosa, hora_dia, dia_año,
                     tilt, azimuth, capacidad_instalada, temp_modulo, eficiencia):
    """Realizar predicción usando el modelo"""
    try:
        if modelo is None or scaler is None:
            return "Error: No se pudo cargar el modelo. Verifica que los archivos estén disponibles."
        
        # Crear array de entrada
        valores_entrada = np.array([[
            ghi, dni, dif, temp_ambiente, velocidad_viento,
            humedad, cobertura_nubosa, hora_dia, dia_año,
            tilt, azimuth, capacidad_instalada, temp_modulo, eficiencia
        ]])
        
        # Escalar los datos
        input_scaled = scaler.transform(valores_entrada)
        
        # Hacer predicción
        prediccion = modelo.predict(input_scaled)[0]
        
        # Asegurar que la predicción no sea negativa
        prediccion = max(0, prediccion)
        
        # Calcular métricas adicionales
        energia_diaria = prediccion * 24
        energia_mensual = energia_diaria * 30
        porcentaje_uso = (prediccion / capacidad_instalada) * 100 if capacidad_instalada > 0 else 0
        
        # Formatear resultados
        resultado = f"""
# ☀️ Predicción de Energía Solar

## Resultado Principal
**Energía Generada: {prediccion:.3f} kW**

## Métricas Adicionales
- **Energía Diaria Estimada**: {energia_diaria:.2f} kWh
- **Energía Mensual Estimada**: {energia_mensual:.2f} kWh
- **Capacidad Utilizada**: {porcentaje_uso:.1f}%

## Valores de Entrada
- GHI: {ghi} W/m²
- DNI: {dni} W/m²
- DIF: {dif} W/m²
- Temperatura Ambiente: {temp_ambiente} °C
- Velocidad del Viento: {velocidad_viento} m/s
- Humedad Relativa: {humedad}%
- Cobertura Nubosa: {cobertura_nubosa}%
- Hora del Día: {hora_dia}
- Día del Año: {dia_año}
- Tilt: {tilt}°
- Azimuth: {azimuth}°
- Capacidad Instalada: {capacidad_instalada} kWp
- Temperatura del Módulo: {temp_modulo} °C
- Eficiencia del Sistema: {eficiencia}
        """
        
        return resultado
    
    except Exception as e:
        return f"Error en la predicción: {e}"

# Crear interfaz Gradio
with gr.Blocks(title="Predicción de Energía Solar", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# ☀️ Predicción de Energía Solar Fotovoltaica")
    gr.Markdown("Ingresa los parámetros del sistema fotovoltaico y las condiciones meteorológicas para predecir la energía generada.")
    
    with gr.Row():
        with gr.Column():
            gr.Markdown("## 🌞 Datos de Irradiación Solar")
            ghi = gr.Slider(0.0, 1500.0, value=500.0, step=10.0, label="GHI (W/m²)")
            dni = gr.Slider(0.0, 1200.0, value=350.0, step=10.0, label="DNI (W/m²)")
            dif = gr.Slider(0.0, 500.0, value=150.0, step=10.0, label="DIF (W/m²)")
            
            gr.Markdown("## 🌡️ Condiciones Ambientales")
            temp_ambiente = gr.Slider(-10.0, 50.0, value=25.0, step=0.5, label="Temperatura Ambiente (°C)")
            temp_modulo = gr.Slider(-5.0, 80.0, value=35.0, step=0.5, label="Temperatura del Módulo (°C)")
            velocidad_viento = gr.Slider(0.0, 30.0, value=5.0, step=0.5, label="Velocidad del Viento (m/s)")
            humedad = gr.Slider(0.0, 100.0, value=60.0, step=1.0, label="Humedad Relativa (%)")
            cobertura_nubosa = gr.Slider(0.0, 100.0, value=20.0, step=1.0, label="Cobertura Nubosa (%)")
        
        with gr.Column():
            gr.Markdown("## ⚙️ Configuración del Sistema")
            capacidad_instalada = gr.Slider(1.0, 1000.0, value=50.0, step=0.5, label="Capacidad Instalada (kWp)")
            eficiencia = gr.Slider(0.1, 1.0, value=0.18, step=0.01, label="Eficiencia del Sistema")
            tilt = gr.Slider(0.0, 90.0, value=30.0, step=1.0, label="Tilt (grados)")
            azimuth = gr.Slider(0.0, 360.0, value=180.0, step=1.0, label="Azimuth (grados)")
            
            gr.Markdown("## 📅 Fecha y Hora")
            hora_dia = gr.Slider(0, 23, value=12, step=1, label="Hora del Día (0-23)")
            dia_año = gr.Slider(1, 365, value=150, step=1, label="Día del Año (1-365)")
    
    btn_prediccion = gr.Button("🔮 Realizar Predicción", variant="primary", size="lg")
    
    resultado = gr.Markdown()
    
    btn_prediccion.click(
        fn=predecir_energia,
        inputs=[ghi, dni, dif, temp_ambiente, velocidad_viento,
                humedad, cobertura_nubosa, hora_dia, dia_año,
                tilt, azimuth, capacidad_instalada, temp_modulo, eficiencia],
        outputs=resultado
    )
    
    gr.Markdown("---")
    gr.Markdown("### ℹ️ Información del Proyecto")
    gr.Markdown("""
    **Modelo**: Random Forest Regressor  
    **R² Score**: 0.9846  
    **RMSE**: 0.0436 kW
    
    Este proyecto es parte del curso de Inteligencia Artificial Nivel Explorador de TalentoTech.
    """)

if __name__ == "__main__":
    demo.launch(share=True)

