"""
Aplicación Web para Predicción de Energía Solar Fotovoltaica
Despliegue del modelo de Machine Learning usando Streamlit
"""

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
from datetime import datetime, date
import plotly.graph_objects as go
import plotly.express as px

# Configuración de la página
st.set_page_config(
    page_title="Predicción de Energía Solar",
    page_icon="☀️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Título principal
st.title("☀️ Predicción de Energía Solar Fotovoltaica")
st.markdown("---")

# Cargar el modelo y el escalador
@st.cache_resource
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
        st.error(f"Error al cargar el modelo: {e}")
        st.info("Asegúrate de que los archivos mejor_modelo.pkl y scaler.pkl estén en la carpeta modelos/")
        return None, None

# Cargar modelo
modelo, scaler = load_model()

# Función para realizar la predicción
def predecir_energia(input_data, modelo, scaler):
    """Realizar predicción usando el modelo"""
    try:
        # Escalar los datos
        input_scaled = scaler.transform(input_data)
        
        # Hacer predicción
        prediccion = modelo.predict(input_scaled)
        
        # Asegurar que la predicción no sea negativa
        prediccion = max(0, prediccion[0])
        
        return prediccion
    except Exception as e:
        st.error(f"Error en la predicción: {e}")
        return None

# Función para crear el dataframe de entrada
def crear_input_dataframe(values):
    """Crear dataframe con las características del modelo"""
    feature_order = [
        'GHI', 'DNI', 'DIF', 'temperatura_ambiente', 'velocidad_viento',
        'humedad_relativa', 'cobertura_nubosa', 'hora_dia', 'dia_año',
        'tilt', 'azimuth', 'capacidad_instalada_kWp', 'temperatura_modulo', 'eficiencia_sistema'
    ]
    
    df = pd.DataFrame([values], columns=feature_order)
    return df

# Sidebar para navegación
st.sidebar.title("📋 Navegación")
pagina = st.sidebar.radio(
    "Selecciona una opción:",
    ["🏠 Predicción Individual", "📊 Predicción en Lote", "ℹ️ Información del Proyecto"]
)

if modelo is None or scaler is None:
    st.warning("⚠️ No se pudo cargar el modelo. Por favor, asegúrate de que los archivos del modelo estén disponibles.")
    st.stop()

# Página: Predicción Individual
if pagina == "🏠 Predicción Individual":
    st.header("Predicción Individual de Energía Solar")
    st.markdown("Ingresa los parámetros del sistema fotovoltaico y las condiciones meteorológicas para predecir la energía generada.")
    
    # Dividir en columnas para mejor organización
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🌞 Datos de Irradiación Solar")
        
        ghi = st.slider(
            "Irradiación Global Horizontal (GHI) - W/m²",
            min_value=0.0,
            max_value=1500.0,
            value=500.0,
            step=10.0,
            help="Irradiación solar total recibida en superficie horizontal"
        )
        
        dni = st.slider(
            "Irradiación Directa Normal (DNI) - W/m²",
            min_value=0.0,
            max_value=1200.0,
            value=350.0,
            step=10.0,
            help="Irradiación solar directa perpendicular a la superficie"
        )
        
        dif = st.slider(
            "Irradiación Difusa (DIF) - W/m²",
            min_value=0.0,
            max_value=500.0,
            value=150.0,
            step=10.0,
            help="Irradiación solar difusa"
        )
        
        st.subheader("🌡️ Condiciones Ambientales")
        
        temp_ambiente = st.slider(
            "Temperatura Ambiente (°C)",
            min_value=-10.0,
            max_value=50.0,
            value=25.0,
            step=0.5,
            help="Temperatura del aire ambiente"
        )
        
        temp_modulo = st.slider(
            "Temperatura del Módulo (°C)",
            min_value=-5.0,
            max_value=80.0,
            value=35.0,
            step=0.5,
            help="Temperatura de los paneles solares"
        )
        
        velocidad_viento = st.slider(
            "Velocidad del Viento (m/s)",
            min_value=0.0,
            max_value=30.0,
            value=5.0,
            step=0.5,
            help="Velocidad del viento"
        )
        
        humedad = st.slider(
            "Humedad Relativa (%)",
            min_value=0.0,
            max_value=100.0,
            value=60.0,
            step=1.0,
            help="Humedad relativa del aire"
        )
        
        cobertura_nubosa = st.slider(
            "Cobertura Nubosa (%)",
            min_value=0.0,
            max_value=100.0,
            value=20.0,
            step=1.0,
            help="Porcentaje de cobertura de nubes"
        )
    
    with col2:
        st.subheader("⚙️ Configuración del Sistema")
        
        capacidad_instalada = st.slider(
            "Capacidad Instalada (kWp)",
            min_value=1.0,
            max_value=1000.0,
            value=50.0,
            step=0.5,
            help="Capacidad máxima del sistema fotovoltaico en kilovatios pico"
        )
        
        eficiencia = st.slider(
            "Eficiencia del Sistema",
            min_value=0.1,
            max_value=1.0,
            value=0.18,
            step=0.01,
            help="Eficiencia de conversión del sistema (ratio AC/DC)"
        )
        
        tilt = st.slider(
            "Inclinación del Panel (Tilt) - grados",
            min_value=0.0,
            max_value=90.0,
            value=30.0,
            step=1.0,
            help="Ángulo de inclinación de los paneles respecto a la horizontal"
        )
        
        azimuth = st.slider(
            "Orientación del Panel (Azimuth) - grados",
            min_value=0.0,
            max_value=360.0,
            value=180.0,
            step=1.0,
            help="Orientación del panel (180° = Sur, 0° = Norte)"
        )
        
        st.subheader("📅 Fecha y Hora")
        
        fecha_seleccionada = st.date_input(
            "Fecha",
            value=date.today(),
            help="Fecha para la predicción"
        )
        
        hora_dia = st.slider(
            "Hora del Día",
            min_value=0,
            max_value=23,
            value=12,
            step=1,
            help="Hora del día (0-23)"
        )
        
        # Calcular día del año
        dia_año = fecha_seleccionada.timetuple().tm_yday
    
    # Botón para realizar predicción
    st.markdown("---")
    col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
    
    with col_btn2:
        if st.button("🔮 Realizar Predicción", type="primary", use_container_width=True):
            # Crear dataframe con los valores de entrada
            valores_entrada = [
                ghi, dni, dif, temp_ambiente, velocidad_viento,
                humedad, cobertura_nubosa, hora_dia, dia_año,
                tilt, azimuth, capacidad_instalada, temp_modulo, eficiencia
            ]
            
            input_df = crear_input_dataframe(valores_entrada)
            
            # Realizar predicción
            prediccion = predecir_energia(input_df, modelo, scaler)
            
            if prediccion is not None:
                # Mostrar resultado
                st.success("✅ Predicción realizada exitosamente!")
                
                # Mostrar métricas en columnas
                col_res1, col_res2, col_res3, col_res4 = st.columns(4)
                
                with col_res1:
                    st.metric("Energía Generada", f"{prediccion:.3f} kW")
                
                # Calcular energía diaria estimada (promedio por hora)
                energia_diaria = prediccion * 24  # Estimación simple
                with col_res2:
                    st.metric("Energía Diaria Estimada", f"{energia_diaria:.2f} kWh")
                
                # Energía mensual estimada
                energia_mensual = energia_diaria * 30
                with col_res3:
                    st.metric("Energía Mensual Estimada", f"{energia_mensual:.2f} kWh")
                
                # Porcentaje de capacidad utilizada
                porcentaje_uso = (prediccion / capacidad_instalada) * 100 if capacidad_instalada > 0 else 0
                with col_res4:
                    st.metric("Capacidad Utilizada", f"{porcentaje_uso:.1f}%")
                
                # Gauge visual
                st.subheader("📊 Visualización de la Predicción")
                
                fig_gauge = go.Figure(go.Indicator(
                    mode = "gauge+number+delta",
                    value = prediccion,
                    domain = {'x': [0, 1], 'y': [0, 1]},
                    title = {'text': "Energía Generada (kW)"},
                    delta = {'reference': capacidad_instalada * 0.8},
                    gauge = {
                        'axis': {'range': [None, capacidad_instalada * 1.2]},
                        'bar': {'color': "darkgreen"},
                        'steps': [
                            {'range': [0, capacidad_instalada * 0.5], 'color': "lightgray"},
                            {'range': [capacidad_instalada * 0.5, capacidad_instalada], 'color': "gray"}
                        ],
                        'threshold': {
                            'line': {'color': "red", 'width': 4},
                            'thickness': 0.75,
                            'value': capacidad_instalada
                        }
                    }
                ))
                
                fig_gauge.update_layout(height=300)
                st.plotly_chart(fig_gauge, use_container_width=True)
                
                # Mostrar valores ingresados
                with st.expander("📋 Ver Valores de Entrada"):
                    valores_df = pd.DataFrame({
                        'Característica': [
                            'GHI (W/m²)', 'DNI (W/m²)', 'DIF (W/m²)',
                            'Temperatura Ambiente (°C)', 'Velocidad del Viento (m/s)',
                            'Humedad Relativa (%)', 'Cobertura Nubosa (%)',
                            'Hora del Día', 'Día del Año',
                            'Tilt (grados)', 'Azimuth (grados)',
                            'Capacidad Instalada (kWp)', 'Temperatura del Módulo (°C)',
                            'Eficiencia del Sistema'
                        ],
                        'Valor': valores_entrada
                    })
                    st.dataframe(valores_df, use_container_width=True, hide_index=True)

# Página: Predicción en Lote
elif pagina == "📊 Predicción en Lote":
    st.header("Predicción en Lote")
    st.markdown("Carga un archivo CSV con múltiples registros para obtener predicciones en lote.")
    
    # Instrucciones
    st.info("""
    **Instrucciones para el archivo CSV:**
    - El archivo debe contener las siguientes columnas:
      - `GHI`, `DNI`, `DIF` (W/m²)
      - `temperatura_ambiente`, `temperatura_modulo` (°C)
      - `velocidad_viento` (m/s)
      - `humedad_relativa`, `cobertura_nubosa` (%)
      - `hora_dia` (0-23), `dia_año` (1-365)
      - `tilt`, `azimuth` (grados)
      - `capacidad_instalada_kWp` (kW)
      - `eficiencia_sistema`
    
    - Puedes descargar un archivo de ejemplo haciendo clic en el botón de abajo.
    """)
    
    # Crear archivo de ejemplo
    ejemplo_data = {
        'GHI': [500, 600, 700],
        'DNI': [350, 420, 490],
        'DIF': [150, 180, 210],
        'temperatura_ambiente': [25, 27, 30],
        'temperatura_modulo': [35, 38, 42],
        'velocidad_viento': [5, 6, 7],
        'humedad_relativa': [60, 55, 50],
        'cobertura_nubosa': [20, 15, 10],
        'hora_dia': [12, 13, 14],
        'dia_año': [150, 150, 150],
        'tilt': [30, 30, 30],
        'azimuth': [180, 180, 180],
        'capacidad_instalada_kWp': [50, 50, 50],
        'eficiencia_sistema': [0.18, 0.18, 0.18]
    }
    df_ejemplo = pd.DataFrame(ejemplo_data)
    
    csv_ejemplo = df_ejemplo.to_csv(index=False)
    st.download_button(
        label="📥 Descargar Archivo de Ejemplo",
        data=csv_ejemplo,
        file_name="ejemplo_prediccion.csv",
        mime="text/csv"
    )
    
    # Cargar archivo
    archivo_cargado = st.file_uploader("Cargar archivo CSV", type=['csv'])
    
    if archivo_cargado is not None:
        try:
            df_cargado = pd.read_csv(archivo_cargado)
            
            st.success(f"✅ Archivo cargado exitosamente: {len(df_cargado)} registros")
            
            # Mostrar preview
            st.subheader("Vista Previa de los Datos")
            st.dataframe(df_cargado.head(10))
            
            # Verificar columnas requeridas
            columnas_requeridas = [
                'GHI', 'DNI', 'DIF', 'temperatura_ambiente', 'velocidad_viento',
                'humedad_relativa', 'cobertura_nubosa', 'hora_dia', 'dia_año',
                'tilt', 'azimuth', 'capacidad_instalada_kWp', 'temperatura_modulo', 'eficiencia_sistema'
            ]
            
            columnas_faltantes = [col for col in columnas_requeridas if col not in df_cargado.columns]
            
            if columnas_faltantes:
                st.error(f"❌ Faltan las siguientes columnas: {', '.join(columnas_faltantes)}")
            else:
                if st.button("🔮 Realizar Predicciones en Lote", type="primary"):
                    with st.spinner("Procesando predicciones..."):
                        # Preparar datos
                        X = df_cargado[columnas_requeridas]
                        
                        # Escalar
                        X_scaled = scaler.transform(X)
                        
                        # Predecir
                        predicciones = modelo.predict(X_scaled)
                        predicciones = np.maximum(0, predicciones)  # Asegurar no negativas
                        
                        # Crear dataframe de resultados
                        df_resultados = df_cargado.copy()
                        df_resultados['energia_generada_kW'] = predicciones
                        df_resultados['energia_diaria_kWh'] = predicciones * 24
                        df_resultados['porcentaje_capacidad'] = (predicciones / df_resultados['capacidad_instalada_kWp']) * 100
                        
                        st.success(f"✅ Se procesaron {len(predicciones)} predicciones")
                        
                        # Mostrar resultados
                        st.subheader("Resultados de las Predicciones")
                        st.dataframe(df_resultados)
                        
                        # Estadísticas
                        col_stat1, col_stat2, col_stat3, col_stat4 = st.columns(4)
                        
                        with col_stat1:
                            st.metric("Total de Registros", len(predicciones))
                        with col_stat2:
                            st.metric("Energía Promedio", f"{predicciones.mean():.3f} kW")
                        with col_stat3:
                            st.metric("Energía Máxima", f"{predicciones.max():.3f} kW")
                        with col_stat4:
                            st.metric("Energía Mínima", f"{predicciones.min():.3f} kW")
                        
                        # Gráfico de distribución
                        fig_hist = px.histogram(
                            df_resultados,
                            x='energia_generada_kW',
                            nbins=30,
                            title='Distribución de Predicciones de Energía',
                            labels={'energia_generada_kW': 'Energía Generada (kW)', 'count': 'Frecuencia'}
                        )
                        st.plotly_chart(fig_hist, use_container_width=True)
                        
                        # Descargar resultados
                        csv_resultados = df_resultados.to_csv(index=False)
                        st.download_button(
                            label="📥 Descargar Resultados (CSV)",
                            data=csv_resultados,
                            file_name=f"predicciones_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                            mime="text/csv"
                        )
        
        except Exception as e:
            st.error(f"Error al procesar el archivo: {e}")

# Página: Información del Proyecto
elif pagina == "ℹ️ Información del Proyecto":
    st.header("ℹ️ Información del Proyecto")
    
    st.subheader("📋 Descripción")
    st.markdown("""
    Este proyecto está orientado a la predicción de energía eléctrica generada en un periodo de tiempo 
    (hora/día) desde un sistema fotovoltaico. Esta predicción sirve para la planificación energética, 
    dimensionamiento de baterías y mejora del despacho de energía renovable.
    """)
    
    st.subheader("🎯 Objetivo")
    st.markdown("""
    Predecir con precisión la energía eléctrica (kW o kWh) que producirá un sistema fotovoltaico en un 
    intervalo de tiempo usando datos meteorológicos y de planta. Esto permite:
    - Optimizar el uso de baterías
    - Reducir desperdicio energético
    - Mejorar integración a la red
    - Aumentar la rentabilidad de instalaciones solares
    """)
    
    st.subheader("🤖 Modelo Utilizado")
    st.markdown("""
    El modelo utilizado es un **Random Forest Regressor**, que fue seleccionado por tener el mejor 
    rendimiento entre los modelos evaluados:
    - Regresión Lineal
    - Random Forest
    - Gradient Boosting
    
    **Métricas del modelo:**
    - R² Score: 0.9846
    - RMSE: 0.0436 kW
    """)
    
    st.subheader("📊 Variables del Modelo")
    
    col_var1, col_var2 = st.columns(2)
    
    with col_var1:
        st.markdown("""
        **Variables Independientes (Entrada):**
        - GHI: Irradiación Global Horizontal (W/m²)
        - DNI: Irradiación Directa Normal (W/m²)
        - DIF: Irradiación Difusa (W/m²)
        - Temperatura Ambiente (°C)
        - Velocidad del Viento (m/s)
        - Humedad Relativa (%)
        - Cobertura Nubosa (%)
        - Hora del Día (0-23)
        - Día del Año (1-365)
        """)
    
    with col_var2:
        st.markdown("""
        **Variables del Sistema:**
        - Tilt: Inclinación del Panel (grados)
        - Azimuth: Orientación del Panel (grados)
        - Capacidad Instalada (kWp)
        - Temperatura del Módulo (°C)
        - Eficiencia del Sistema
        
        **Variable Dependiente (Salida):**
        - Energía Generada (kW)
        """)
    
    st.subheader("🛠️ Tecnologías Utilizadas")
    st.markdown("""
    - **Python 3.8+**
    - **Scikit-learn**: Machine Learning
    - **Streamlit**: Interfaz web interactiva
    - **Pandas & NumPy**: Manipulación de datos
    - **Plotly**: Visualizaciones interactivas
    """)
    
    st.subheader("📚 Dataset")
    st.markdown("""
    El modelo fue entrenado con datos del dataset de Kaggle:
    - **Enlace**: https://www.kaggle.com/datasets/anikannal/solar-power-generation-data
    - **Plantas**: 2 plantas fotovoltaicas
    - **Registros**: 6,417 registros de generación de energía
    """)
    
    st.subheader("🚀 Despliegue")
    st.markdown("""
    Esta aplicación web permite:
    - Realizar predicciones individuales con interfaz interactiva
    - Procesar predicciones en lote mediante archivos CSV
    - Visualizar resultados de forma intuitiva
    - Exportar resultados para análisis posterior
    
    **Desplegable en:**
    - Localmente mediante Streamlit
    - En la nube mediante Streamlit Cloud, Render, Heroku, etc.
    """)
    
    st.markdown("---")
    st.markdown("**Proyecto Final - Inteligencia Artificial Nivel Explorador**  \nTalentoTech")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: gray;'>"
    "Desarrollado con ❤️ usando Streamlit | "
    "Proyecto de Predicción de Energía Solar Fotovoltaica"
    "</div>",
    unsafe_allow_html=True
)

