# 🌐 Despliegue Web - Predicción de Energía Solar

Aplicación web interactiva para predecir la energía generada por sistemas fotovoltaicos usando Machine Learning.

## 📋 Descripción

Esta aplicación web permite realizar predicciones de energía solar fotovoltaica mediante una interfaz interactiva. Está construida con **Streamlit** y utiliza el modelo entrenado de **Random Forest** para realizar las predicciones.

## 🚀 Características

- ✅ **Predicción Individual**: Interfaz interactiva con sliders para ajustar todas las variables
- ✅ **Predicción en Lote**: Carga archivos CSV con múltiples registros
- ✅ **Visualizaciones Interactivas**: Gráficos y métricas en tiempo real
- ✅ **Exportación de Resultados**: Descarga de predicciones en formato CSV

## 📁 Estructura

```
despliegue/
│
├── app.py                  # Aplicación Streamlit principal
├── requirements.txt        # Dependencias del proyecto
├── README.md              # Este archivo
│
└── ../modelos/            # Carpeta con modelos entrenados (nivel superior)
    ├── mejor_modelo.pkl   # Modelo Random Forest entrenado
    └── scaler.pkl         # Escalador de características
```

## 🔧 Instalación

### 1. Instalar Dependencias

```bash
pip install -r requirements.txt
```

O instalar individualmente:

```bash
pip install streamlit pandas numpy scikit-learn joblib plotly
```

### 2. Verificar Modelos

Asegúrate de que los archivos del modelo estén en la carpeta `modelos/` (un nivel superior):

```
TalentoTeach/
├── modelos/
│   ├── mejor_modelo.pkl
│   └── scaler.pkl
└── despliegue/
    └── app.py
```

## 🎨 Versiones Disponibles

Esta carpeta incluye dos versiones de la aplicación:

1. **app.py**: Versión completa con Streamlit (recomendada)
   - Interfaz más completa con múltiples páginas
   - Predicción individual y en lote
   - Visualizaciones interactivas con Plotly
   - Exportación de resultados

2. **app_gradio.py**: Versión alternativa con Gradio
   - Interfaz más simple y rápida
   - Ideal para prototipos rápidos
   - Despliegue más simple

## ▶️ Ejecución Local

### Opción 1: Streamlit (Recomendado)

Desde la carpeta despliegue:

```bash
cd despliegue
python -m streamlit run app.py
```

### Opción 2: Gradio (Alternativa)

```bash
cd despliegue
pip install gradio
python app_gradio.py
```

### Opción 2: Desde la raíz del proyecto

```bash
python -m streamlit run despliegue/app.py
```

> **💡 Nota importante:** Si el comando `streamlit` no funciona en Windows (error: "no se reconoce como comando"), siempre usa `python -m streamlit` en su lugar. Esto es normal y es la forma recomendada.

### Opción 3: Usar el script de inicio

**Windows:**
```bash
run_app.bat
```
O la versión mejorada:
```bash
iniciar_app.bat
```

**Linux/Mac:**
```bash
chmod +x run_app.sh
./run_app.sh
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`

**Troubleshooting:** Si encuentras problemas, consulta `SOLUCION_PROBLEMAS.md`

## 🌐 Despliegue en la Nube

### Streamlit Cloud

1. Sube tu proyecto a GitHub
2. Ve a [share.streamlit.io](https://share.streamlit.io)
3. Conecta tu repositorio
4. Configura la ruta: `despliegue/app.py`
5. ¡Despliega!

### Render

1. Crea un nuevo servicio "Web Service" en Render
2. Conecta tu repositorio de GitHub
3. Configura:
   - **Build Command**: `pip install -r despliegue/requirements.txt`
   - **Start Command**: `streamlit run despliegue/app.py --server.port $PORT --server.address 0.0.0.0`
4. ¡Despliega!

### Heroku

1. Crea un archivo `Procfile` en la raíz:
   ```
   web: streamlit run despliegue/app.py --server.port=$PORT --server.address=0.0.0.0
   ```

2. Despliega usando Heroku CLI:
   ```bash
   heroku create tu-app-nombre
   git push heroku main
   ```

## 📊 Uso de la Aplicación

### Predicción Individual

1. Selecciona "🏠 Predicción Individual" en el menú lateral
2. Ajusta los parámetros usando los sliders:
   - Datos de irradiación solar (GHI, DNI, DIF)
   - Condiciones ambientales (temperatura, viento, humedad)
   - Configuración del sistema (capacidad, eficiencia, orientación)
   - Fecha y hora
3. Haz clic en "🔮 Realizar Predicción"
4. Visualiza los resultados y métricas

### Predicción en Lote

1. Selecciona "📊 Predicción en Lote" en el menú lateral
2. Descarga el archivo de ejemplo o prepara tu propio CSV
3. Carga el archivo CSV con las columnas requeridas
4. Haz clic en "🔮 Realizar Predicciones en Lote"
5. Visualiza y descarga los resultados

### Formato del CSV para Predicciones en Lote

El archivo CSV debe contener las siguientes columnas:

- `GHI` (W/m²)
- `DNI` (W/m²)
- `DIF` (W/m²)
- `temperatura_ambiente` (°C)
- `temperatura_modulo` (°C)
- `velocidad_viento` (m/s)
- `humedad_relativa` (%)
- `cobertura_nubosa` (%)
- `hora_dia` (0-23)
- `dia_año` (1-365)
- `tilt` (grados)
- `azimuth` (grados)
- `capacidad_instalada_kWp` (kW)
- `eficiencia_sistema` (ratio)

## 🎯 Variables del Modelo

### Variables de Entrada

**Irradiación Solar:**
- GHI: Irradiación Global Horizontal (W/m²)
- DNI: Irradiación Directa Normal (W/m²)
- DIF: Irradiación Difusa (W/m²)

**Condiciones Ambientales:**
- Temperatura Ambiente (°C)
- Temperatura del Módulo (°C)
- Velocidad del Viento (m/s)
- Humedad Relativa (%)
- Cobertura Nubosa (%)

**Configuración del Sistema:**
- Capacidad Instalada (kWp)
- Eficiencia del Sistema
- Inclinación (Tilt) - grados
- Orientación (Azimuth) - grados

**Características Temporales:**
- Hora del Día (0-23)
- Día del Año (1-365)

### Variable de Salida

- **Energía Generada (kW)**: Predicción de la energía eléctrica generada

## 📈 Métricas del Modelo

- **R² Score**: 0.9846
- **RMSE**: 0.0436 kW
- **Modelo**: Random Forest Regressor

## 🛠️ Tecnologías

- **Streamlit**: Framework web para aplicaciones de datos
- **Scikit-learn**: Machine Learning
- **Pandas**: Manipulación de datos
- **NumPy**: Cálculos numéricos
- **Plotly**: Visualizaciones interactivas
- **Joblib**: Carga de modelos

## 📝 Notas

- El modelo debe estar previamente entrenado y guardado en la carpeta `modelos/`
- Los valores de predicción se ajustan automáticamente para evitar valores negativos
- La aplicación está optimizada para diferentes tamaños de pantalla

## 🔗 Enlaces Útiles

- [Documentación de Streamlit](https://docs.streamlit.io/)
- [Streamlit Cloud](https://streamlit.io/cloud)
- [Render](https://render.com/)
- [Heroku](https://www.heroku.com/)

## 📄 Licencia

Este proyecto es parte del curso de Inteligencia Artificial Nivel Explorador de TalentoTech.

---

**Desarrollado con ❤️ usando Streamlit**

