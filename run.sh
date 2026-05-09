#!/bin/bash

# Define el nombre de la carpeta del entorno virtual
VENV_DIR=".venv"

echo "=== Iniciando Proyecto Cartas ==="

# 1. Comprueba si la carpeta .venv NO existe
if [ ! -d "$VENV_DIR" ]; then
    echo "⚙️  No se encontró el entorno virtual. Creándolo ahora..."
    python3 -m venv $VENV_DIR
    
    echo "🔄 Activando el entorno virtual..."
    source $VENV_DIR/bin/activate
    
    echo "📦 Instalando dependencias desde requirements.txt..."
    pip install --upgrade pip # Actualiza pip por si acaso
    pip install -r requirements.txt
else
    echo "✅ El entorno virtual ya existe. Activándolo..."
    source $VENV_DIR/bin/activate
fi

# 2. Ejecutar los scripts del proyecto
echo "🖼️  Procesando el PDF y extrayendo cartas (src/procesador.py)..."
python src/procesador.py

echo "🌐 Generando archivos HTML (src/generador_html.py)..."
python src/generador_html.py

echo "✨ ¡Proceso finalizado con éxito! Revisa tus archivos HTML."
