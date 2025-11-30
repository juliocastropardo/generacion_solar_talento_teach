@echo off
echo ====================================
echo  Prediccion de Energia Solar
echo  Aplicacion Web con Streamlit
echo ====================================
echo.

cd /d "%~dp0"

echo Verificando instalacion de Streamlit...
python -c "import streamlit" 2>nul
if errorlevel 1 (
    echo Streamlit no esta instalado. Instalando dependencias...
    echo.
    pip install -r requirements.txt
    if errorlevel 1 (
        echo.
        echo ERROR: No se pudieron instalar las dependencias.
        echo Por favor, instala manualmente: pip install -r requirements.txt
        pause
        exit /b 1
    )
)

echo.
echo Verificando que los archivos del modelo esten disponibles...
if not exist "..\modelos\mejor_modelo.pkl" (
    if not exist "modelos\mejor_modelo.pkl" (
        echo.
        echo ADVERTENCIA: No se encontro el archivo mejor_modelo.pkl
        echo Asegurate de haber ejecutado el notebook para generar los modelos.
        echo.
    )
)

echo.
echo Iniciando aplicacion...
echo.
echo La aplicacion se abrira automaticamente en tu navegador.
echo Presiona Ctrl+C para detener el servidor.
echo.

python -m streamlit run app.py

pause

