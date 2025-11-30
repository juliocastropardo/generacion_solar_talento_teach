# Predicción de Generación de Energía Solar Fotovoltaica

## Proyecto Final - Inteligencia Artificial Nivel Explorador

---

## 👥 Equipo

- Julio Cesar Castro
- Diana Castro Giraldo

---

## 🎯 Problema a Resolver

Predecir con precisión la energía eléctrica (kW o kWh) que producirá un sistema fotovoltaico en un intervalo de tiempo (por ejemplo, cada 15 minutos o cada hora) usando datos meteorológicos y de planta.

### Objetivos Específicos:
- Optimizar el uso de baterías
- Reducir desperdicio de energía
- Mejorar integración a la red eléctrica
- Aumentar la rentabilidad de instalaciones solares

---

## 📖 Contexto

### Importancia del Problema

La energía solar fotovoltaica es una fuente de energía renovable cada vez más importante en la transición energética mundial. Sin embargo, la generación de energía solar es altamente variable debido a:

- Condiciones meteorológicas cambiantes
- Variaciones estacionales
- Patrones diarios de irradiación solar

### Aplicaciones Prácticas

1. **Planificación Energética**: Anticipar la producción para gestionar la demanda
2. **Dimensionamiento de Baterías**: Determinar el tamaño óptimo de sistemas de almacenamiento
3. **Despacho de Energía**: Mejorar la integración de energía renovable a la red
4. **Optimización Económica**: Maximizar el retorno de inversión en instalaciones solares

---

## 🔬 Solución: Proceso de Desarrollo

### 1. Análisis Exploratorio de Datos (EDA)

- Exploración de las variables del dataset
- Análisis de correlaciones entre variables
- Identificación de valores faltantes y outliers
- Visualización de distribuciones y relaciones

### 2. Preprocesamiento de Datos

- Manejo de valores nulos
- Normalización de características (StandardScaler)
- División en conjuntos de entrenamiento y prueba (80/20)

### 3. Modelado

Se entrenaron y compararon tres modelos de machine learning:

#### a) Regresión Lineal
- Modelo básico de regresión
- Ventajas: Simple, interpretable, rápido
- Desventajas: Puede no capturar relaciones no lineales

#### b) Random Forest
- Modelo de ensemble basado en árboles de decisión
- Ventajas: Maneja relaciones no lineales, robusto a outliers
- Desventajas: Menos interpretable, puede sobreajustar

#### c) Gradient Boosting
- Modelo de boosting secuencial
- Ventajas: Alto rendimiento, maneja relaciones complejas
- Desventajas: Más lento en entrenamiento, requiere ajuste de hiperparámetros

### 4. Evaluación y Selección del Modelo

**Métricas utilizadas:**
- **RMSE** (Root Mean Squared Error): Mide el error promedio en las mismas unidades que la variable objetivo
- **MAE** (Mean Absolute Error): Error absoluto promedio
- **R² Score**: Coeficiente de determinación (proporción de varianza explicada)

**Criterio de selección:** El modelo con mayor R² Score en el conjunto de prueba

### 5. Modelo Seleccionado

[El modelo seleccionado se determinará automáticamente al ejecutar el notebook]

**Rendimiento del modelo:**
- R² Score: [Se completará al ejecutar]
- RMSE: [Se completará al ejecutar]
- MAE: [Se completará al ejecutar]

---

## 🚀 Pasos a Seguir (Continuación del Proyecto)

### Corto Plazo (1-2 meses)

1. **Optimización de Hiperparámetros**
   - Usar GridSearchCV o RandomizedSearchCV
   - Optimizar parámetros del modelo seleccionado
   - Mejorar el rendimiento del modelo

2. **Validación Cruzada**
   - Implementar k-fold cross-validation
   - Obtener estimaciones más robustas del rendimiento
   - Reducir el riesgo de sobreajuste

3. **Feature Engineering**
   - Crear nuevas características derivadas
   - Transformaciones de variables (log, polinómicas)
   - Selección de características más relevantes

### Mediano Plazo (3-6 meses)

4. **Integración de Datos en Tiempo Real**
   - Conectar con APIs meteorológicas
   - Implementar actualización automática de datos
   - Sistema de predicción en tiempo real

5. **Mejora del Modelo**
   - Probar modelos más avanzados (XGBoost, LightGBM, Neural Networks)
   - Implementar modelos de series temporales (LSTM, ARIMA)
   - Ensemble de múltiples modelos

6. **Despliegue en Producción**
   - Desplegar modelo en la nube (AWS, Azure, GCP)
   - Crear API REST para predicciones
   - Implementar monitoreo y logging

### Largo Plazo (6+ meses)

7. **Sistema de Monitoreo**
   - Dashboard de métricas en tiempo real
   - Alertas automáticas de anomalías
   - Tracking de rendimiento del modelo

8. **Aprendizaje Continuo**
   - Implementar reentrenamiento automático periódico
   - A/B testing de nuevos modelos
   - Feedback loop con datos reales

9. **Expansión del Proyecto**
   - Extender a múltiples ubicaciones geográficas
   - Incluir otros tipos de energía renovable
   - Integración con sistemas de gestión energética

---

## 📊 Resultados Esperados

### Impacto Técnico
- Precisión en predicciones mejorada
- Reducción del error de predicción
- Modelo robusto y confiable

### Impacto Práctico
- Optimización del uso de baterías (reducción de costos)
- Mejor integración a la red eléctrica
- Aumento de la rentabilidad de instalaciones solares
- Reducción del desperdicio de energía

---

## 🛠️ Tecnologías y Herramientas

- **Python** - Lenguaje de programación
- **Scikit-learn** - Machine Learning
- **Pandas & NumPy** - Manipulación de datos
- **Matplotlib & Seaborn** - Visualizaciones
- **Streamlit** - Interfaz web interactiva
- **Plotly** - Visualizaciones interactivas
- **Jupyter Notebook** - Desarrollo y análisis

---

## 📁 Entregables del Proyecto

1. ✅ **Notebook** - Análisis completo, preprocesamiento, modelado y evaluación
2. ✅ **Aplicación Web** - Despliegue interactivo con Streamlit
3. ✅ **Presentación** - Este documento con toda la información del proyecto
4. ⏳ **Repositorio GitHub** - (Opcional) Código fuente y documentación

---

## 📚 Referencias

- Dataset: https://www.kaggle.com/datasets/anikannal/solar-power-generation-data
- Streamlit: https://streamlit.io/
- Scikit-learn: https://scikit-learn.org/

---

## 🙏 Agradecimientos

Agradecemos a TalentoTech por la oportunidad de desarrollar este proyecto y aplicar los conocimientos adquiridos en el curso de Inteligencia Artificial Nivel Explorador.

---

**Proyecto Final - Inteligencia Artificial Nivel Explorador**  
TalentoTech

