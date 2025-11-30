# Predicción de Generación de Energía Solar Fotovoltaica

## 📋 Descripción del Proyecto

Proyecto orientado a la predicción de energía eléctrica generada en un periodo (hora/día) desde un sistema fotovoltaico. Esta predicción sirve para la planificación energética, dimensionamiento de baterías y mejora del despacho de energía renovable.

## 🎯 Objetivo

Predecir con precisión la energía eléctrica (kW o kWh) que producirá un sistema fotovoltaico en un intervalo de tiempo usando datos meteorológicos y de planta. Optimizar el uso de baterías, reducir desperdicio, mejorar integración a la red y aumentar la rentabilidad de instalaciones solares.

## 📊 Variables del Modelo

### Variables Independientes (X)
- Irradiación solar (GHI) - Irradiación Global Horizontal
- Irradiación directa (DNI) - Irradiación Directa Normal
- Irradiación difusa (DIF)
- Temperatura ambiente
- Velocidad del viento
- Humedad relativa
- Cobertura nubosa
- Hora del día
- Día del año
- Inclinación del panel (tilt)
- Orientación del panel (azimuth)
- Capacidad instalada (kWp)
- Temperatura del módulo
- Eficiencia del sistema

### Variable Dependiente (Y)
- **Energía generada (kW o kWh)**

## 📁 Estructura del Proyecto

```
TalentoTeach/
│
├── prediccion_energia_solar.ipynb  # Notebook principal con análisis y modelado
├── app.py                          # Aplicación Streamlit para despliegue
├── requirements.txt                # Dependencias del proyecto
├── README.md                       # Este archivo
├── presentacion.md                 # Presentación del proyecto
├── Especificaciones.txt           # Especificaciones del proyecto
│
└── modelos/                        # Carpeta para modelos guardados (se crea al ejecutar el notebook)
    ├── mejor_modelo.pkl
    └── scaler.pkl
```

## 🚀 Instalación y Uso

### 1. Instalar Dependencias

```bash
pip install -r requirements.txt
```

### 2. Descargar el Dataset

El dataset debe descargarse desde Kaggle:
- **Enlace:** https://www.kaggle.com/datasets/anikannal/solar-power-generation-data
- Coloca el archivo CSV en la carpeta `data/` o en la raíz del proyecto

### 3. Ejecutar el Notebook

```bash
jupyter notebook prediccion_energia_solar.ipynb
```

Ejecuta todas las celdas del notebook para:
- Cargar y explorar los datos
- Realizar análisis exploratorio
- Preprocesar los datos
- Entrenar múltiples modelos
- Evaluar y seleccionar el mejor modelo
- Guardar el modelo entrenado

### 4. Ejecutar la Aplicación Web

```bash
streamlit run app.py
```

La aplicación se abrirá en tu navegador en `http://localhost:8501`

## 🎨 Características de la Aplicación

### Predicción Individual
- Interfaz interactiva con sliders para ajustar todas las variables
- Visualización en tiempo real de la predicción
- Métricas adicionales (energía diaria y mensual estimada)
- Gauge visual para mostrar la energía generada

### Predicción Múltiple
- Carga de archivos CSV con múltiples registros
- Predicciones en lote
- Visualización de resultados
- Descarga de resultados en CSV

### Información del Proyecto
- Descripción completa del proyecto
- Detalles de las variables utilizadas
- Información sobre el dataset
- Tecnologías utilizadas

## 🔬 Modelos Implementados

El proyecto compara tres modelos de machine learning:

1. **Regresión Lineal** - Modelo básico de regresión
2. **Random Forest** - Modelo de ensemble basado en árboles
3. **Gradient Boosting** - Modelo de boosting secuencial

El mejor modelo se selecciona automáticamente según el R² Score en el conjunto de prueba.

## 📈 Métricas de Evaluación

- **RMSE** (Root Mean Squared Error) - Error cuadrático medio
- **MAE** (Mean Absolute Error) - Error absoluto medio
- **R² Score** - Coeficiente de determinación

## 🛠️ Tecnologías Utilizadas

- **Python 3.8+**
- **Scikit-learn** - Machine Learning
- **Pandas** - Manipulación de datos
- **NumPy** - Cálculos numéricos
- **Matplotlib & Seaborn** - Visualizaciones estáticas
- **Streamlit** - Interfaz web interactiva
- **Plotly** - Visualizaciones interactivas
- **Jupyter Notebook** - Desarrollo y análisis

## 📝 Entregables

1. ✅ **Notebook** - Análisis completo y modelado
2. ✅ **Aplicación Web** - Despliegue interactivo con Streamlit
3. ✅ **Documentación** - README y presentación
4. ⏳ **Presentación** - Documento con equipo, problema, contexto, solución y pasos a seguir

## 👥 Equipo

[Completar con información del equipo]

## 📚 Referencias

- Dataset: https://www.kaggle.com/datasets/anikannal/solar-power-generation-data
- Streamlit: https://streamlit.io/
- Scikit-learn: https://scikit-learn.org/

## 📄 Licencia

Este proyecto es parte del curso de Inteligencia Artificial Nivel Explorador de TalentoTech.

---

**Proyecto Final - Inteligencia Artificial Nivel Explorador**  
TalentoTech

