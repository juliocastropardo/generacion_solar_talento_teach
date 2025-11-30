#!/bin/bash

echo "===================================="
echo " Predicción de Energía Solar"
echo " Aplicación Web con Streamlit"
echo "===================================="
echo ""

cd "$(dirname "$0")"

echo "Verificando instalación de Streamlit..."
if ! python3 -c "import streamlit" 2>/dev/null; then
    echo "Streamlit no está instalado. Instalando dependencias..."
    pip3 install -r requirements.txt
fi

echo ""
echo "Iniciando aplicación..."
echo ""
echo "La aplicación se abrirá automáticamente en tu navegador."
echo "Presiona Ctrl+C para detener el servidor."
echo ""

python3 -m streamlit run app.py

