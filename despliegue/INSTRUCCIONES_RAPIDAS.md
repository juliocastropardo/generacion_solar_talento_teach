# 🚀 Instrucciones Rápidas de Despliegue

## Inicio Rápido Local

### Windows
```bash
cd despliegue
run_app.bat
```

### Linux/Mac
```bash
cd despliegue
chmod +x run_app.sh
./run_app.sh
```

### Manual
```bash
cd despliegue
pip install -r requirements.txt
python -m streamlit run app.py
```

**Nota:** Si el comando `streamlit` no funciona, usa siempre `python -m streamlit` en su lugar.

## Despliegue en Streamlit Cloud

1. Sube tu proyecto a GitHub
2. Ve a [share.streamlit.io](https://share.streamlit.io)
3. Conecta tu repositorio
4. Ruta de la app: `despliegue/app.py`
5. ¡Listo!

## Despliegue en Render

1. Conecta tu repositorio en Render
2. Crea un nuevo Web Service
3. Usa el archivo `render.yaml` para configuración automática
4. O configura manualmente:
   - Build: `pip install -r despliegue/requirements.txt`
   - Start: `streamlit run despliegue/app.py --server.port=$PORT --server.address=0.0.0.0`

## Requisitos Previos

- Python 3.8+
- Archivos del modelo en `../modelos/`:
  - `mejor_modelo.pkl`
  - `scaler.pkl`

## Verificar Instalación

```bash
python -c "import streamlit; import pandas; import numpy; import sklearn; import plotly; print('✅ Todo instalado correctamente')"
```

## Solución de Problemas

**Error al cargar el modelo:**
- Verifica que los archivos `.pkl` estén en `modelos/`
- Ejecuta el notebook para generar los modelos si faltan

**Puerto en uso:**
```bash
python -m streamlit run app.py --server.port 8502
```

**Si streamlit no se reconoce como comando:**
- Usa siempre: `python -m streamlit run app.py`
- Esto funciona incluso si streamlit no está en el PATH de Windows

**Dependencias faltantes:**
```bash
pip install -r requirements.txt --upgrade
```

