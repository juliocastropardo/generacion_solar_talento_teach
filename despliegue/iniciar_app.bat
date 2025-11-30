@echo off
REM Script alternativo mejorado para iniciar la aplicación
REM Este script es más robusto y maneja mejor los errores

setlocal enabledelayedexpansion

echo ====================================
echo  Prediccion de Energia Solar
echo  Aplicacion Web con Streamlit
echo ====================================
echo.

cd /d "%~dp0"

REM Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no esta instalado o no esta en el PATH.
    echo Por favor, instala Python 3.8 o superior.
    pause
    exit /b 1
)

echo [OK] Python encontrado
python --version

REM Verificar pip
python -m pip --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: pip no esta disponible.
    pause
    exit /b 1
)

echo [OK] pip encontrado
echo.

REM Verificar e instalar dependencias
echo Verificando dependencias...
python -c "import streamlit" 2>nul
if errorlevel 1 (
    echo.
    echo Streamlit no esta instalado.
    echo Instalando dependencias desde requirements.txt...
    echo.
    python -m pip install -r requirements.txt
    if errorlevel 1 (
        echo.
        echo ERROR: No se pudieron instalar las dependencias.
        echo.
        echo Por favor, instala manualmente ejecutando:
        echo   pip install -r requirements.txt
        echo.
        pause
        exit /b 1
    )
    echo.
    echo [OK] Dependencias instaladas correctamente
) else (
    echo [OK] Streamlit ya esta instalado
)

echo.

REM Verificar archivos del modelo
set MODELO_ENCONTRADO=0
if exist "..\modelos\mejor_modelo.pkl" (
    set MODELO_ENCONTRADO=1
    echo [OK] Modelo encontrado en ..\modelos\
) else if exist "modelos\mejor_modelo.pkl" (
    set MODELO_ENCONTRADO=1
    echo [OK] Modelo encontrado en modelos\
) else (
    echo.
    echo [!] ADVERTENCIA: No se encontro el archivo mejor_modelo.pkl
    echo     La aplicacion podria no funcionar correctamente.
    echo     Asegurate de haber ejecutado el notebook para generar los modelos.
    echo.
)

echo.
echo ====================================
echo  Iniciando aplicacion Streamlit
echo ====================================
echo.
echo La aplicacion se abrira automaticamente en tu navegador.
echo Presiona Ctrl+C para detener el servidor.
echo.
echo ====================================
echo.

REM Ejecutar Streamlit como modulo de Python
python -m streamlit run app.py

REM Si llegamos aqui, la aplicacion se cerro
echo.
echo La aplicacion se ha cerrado.
pause

