# 📋 Instrucciones Rápidas

## 🚀 Inicio Rápido

### Paso 1: Instalar Dependencias

```bash
pip install -r requirements.txt
```

### Paso 2: Descargar el Dataset

1. Ve a: https://www.kaggle.com/datasets/anikannal/solar-power-generation-data
2. Descarga el dataset
3. Coloca el archivo CSV en la carpeta `data/` o en la raíz del proyecto

**Nota:** Si no tienes el dataset, el notebook generará datos de ejemplo automáticamente.

### Paso 3: Ejecutar el Notebook

```bash
jupyter notebook prediccion_energia_solar.ipynb
```

Ejecuta todas las celdas del notebook. Esto:
- Cargará y explorará los datos
- Entrenará los modelos
- Guardará el mejor modelo en `modelos/mejor_modelo.pkl`

### Paso 4: Ejecutar la Aplicación Web

**Windows:**
```bash
run_app.bat
```

**Linux/Mac:**
```bash
chmod +x run_app.sh
./run_app.sh
```

**O directamente:**
```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`

## 📝 Entregables

1. ✅ **Notebook** (`prediccion_energia_solar.ipynb`) - Listo para ejecutar
2. ✅ **Aplicación Web** (`app.py`) - Lista para ejecutar después de entrenar el modelo
3. ✅ **Presentación** (`presentacion.md`) - Completar con información del equipo
4. ✅ **README** (`README.md`) - Documentación completa

## ⚠️ Notas Importantes

- **Primero ejecuta el notebook** para entrenar y guardar el modelo
- La aplicación web requiere que el modelo esté guardado en `modelos/`
- Si no tienes el dataset real, el notebook generará datos de ejemplo
- Completa la información del equipo en `presentacion.md`

## 🐛 Solución de Problemas

### Error: "Modelo no encontrado"
- Asegúrate de haber ejecutado el notebook completo
- Verifica que existan los archivos `modelos/mejor_modelo.pkl` y `modelos/scaler.pkl`

### Error: "Módulo no encontrado"
- Ejecuta: `pip install -r requirements.txt`
- Asegúrate de estar en el entorno virtual correcto

### La aplicación no se abre
- Verifica que Streamlit esté instalado: `pip install streamlit`
- Intenta ejecutar directamente: `streamlit run app.py`

## 📞 Soporte

Para más información, consulta el `README.md` completo.

