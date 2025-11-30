# 🔧 Solución de Problemas

## Problema: "streamlit no se reconoce como un comando"

### Solución Rápida
Usa siempre el comando con `python -m`:

```bash
python -m streamlit run app.py
```

### ¿Por qué ocurre?
En Windows, cuando instalas paquetes con pip, a veces los scripts no se agregan automáticamente al PATH del sistema. Ejecutar Streamlit como módulo de Python (`python -m streamlit`) siempre funciona.

### Solución Permanente

1. **Verificar dónde están los scripts:**
   ```bash
   python -m pip show streamlit
   ```
   Busca la ruta en "Location"

2. **Agregar al PATH (opcional):**
   - Ve a Configuración del Sistema > Variables de Entorno
   - Agrega la carpeta de Scripts de Python al PATH
   - Normalmente está en: `C:\Python313\Scripts\` (ajusta según tu versión)

3. **O simplemente usa siempre:**
   ```bash
   python -m streamlit run app.py
   ```

## Problema: No se encuentra el modelo

### Error
```
Error al cargar el modelo: [Errno 2] No such file or directory: 'modelos/mejor_modelo.pkl'
```

### Solución
1. Verifica que hayas ejecutado el notebook `prediccion_energia_solar.ipynb`
2. Los archivos deben estar en:
   - `modelos/mejor_modelo.pkl`
   - `modelos/scaler.pkl`

3. Si están en otra ubicación, mueve la carpeta `modelos/` al nivel correcto:
   ```
   TalentoTeach/
   ├── modelos/          ← Aquí deben estar
   │   ├── mejor_modelo.pkl
   │   └── scaler.pkl
   └── despliegue/
       └── app.py
   ```

## Problema: Dependencias faltantes

### Error
```
ModuleNotFoundError: No module named 'streamlit'
```

### Solución
Instala las dependencias:

```bash
cd despliegue
pip install -r requirements.txt
```

O instala individualmente:

```bash
pip install streamlit pandas numpy scikit-learn joblib plotly
```

## Problema: Puerto en uso

### Error
```
Port 8501 is already in use.
```

### Solución
Usa otro puerto:

```bash
python -m streamlit run app.py --server.port 8502
```

O cierra la aplicación que está usando el puerto 8501.

## Problema: La aplicación no se abre en el navegador

### Solución
1. La aplicación está corriendo en: `http://localhost:8501`
2. Abre manualmente tu navegador y ve a esa dirección
3. O verifica el mensaje en la consola para ver la URL exacta

## Problema: Error al procesar predicción

### Posibles causas:
1. **Valores fuera de rango**: Algunos valores de entrada pueden estar fuera del rango esperado
2. **Modelo no cargado**: Verifica que los archivos del modelo existan
3. **Formato de datos incorrecto**: En predicción en lote, verifica que el CSV tenga el formato correcto

### Solución:
- Revisa los valores de entrada
- Verifica que el modelo esté correctamente cargado
- Consulta los logs en la consola para más detalles

## Problema: La aplicación es muy lenta

### Posibles causas:
1. Primera carga del modelo (normal)
2. Sistema con pocos recursos

### Solución:
- La primera carga siempre es más lenta
- Cierra otras aplicaciones que consuman recursos
- Considera usar un servidor más potente para producción

## Verificar que todo funciona

Ejecuta el script de verificación:

```bash
cd despliegue
python verificar_setup.py
```

Este script verificará:
- ✅ Dependencias instaladas
- ✅ Archivos del modelo disponibles
- ✅ Archivos de la aplicación presentes

## Comandos Útiles

### Verificar instalación de Streamlit
```bash
python -m streamlit --version
```

### Verificar todas las dependencias
```bash
python -c "import streamlit; import pandas; import numpy; import sklearn; import plotly; print('✅ Todo OK')"
```

### Instalar/Actualizar Streamlit
```bash
pip install --upgrade streamlit
```

### Ver logs detallados
```bash
python -m streamlit run app.py --logger.level=debug
```

## Obtener Ayuda

Si el problema persiste:

1. Ejecuta el script de verificación: `python verificar_setup.py`
2. Revisa los mensajes de error en la consola
3. Verifica que todos los requisitos estén cumplidos:
   - Python 3.8+
   - Modelos generados
   - Dependencias instaladas

## Contacto

Para más ayuda, revisa:
- [Documentación de Streamlit](https://docs.streamlit.io/)
- README.md en esta carpeta
- INSTRUCCIONES_RAPIDAS.md

