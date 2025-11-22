#!/bin/bash

echo "==============================================="
echo "🔧 AI Fitness Assistant — Environment Setup"
echo "==============================================="

# Detect project root
BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
VENV_DIR="$BASE_DIR/.venv"
REQUIREMENTS_FILE="$BASE_DIR/requirements.txt"

# Detect python3.10 or fallback python3
PYTHON_BIN=$(which python3.10 || which python3)

echo "📌 Project Directory: $BASE_DIR"
echo "🐍 Using Python: $PYTHON_BIN"
echo ""

# ---------------------------------------------
# STEP 1 — CREATE VENV
# ---------------------------------------------
if [ -d "$VENV_DIR" ]; then
    echo "🟡 Virtual environment already exists at .venv"
else
    echo "⚙️ Creating virtual environment..."
    $PYTHON_BIN -m venv "$VENV_DIR"
    echo "✅ .venv created"
fi

# Activate venv
source "$VENV_DIR/bin/activate"
echo "🟢 Virtual environment activated"
echo ""

# ---------------------------------------------
# STEP 2 — INSTALL DEPENDENCIES
# ---------------------------------------------
if [ ! -f "$REQUIREMENTS_FILE" ]; then
    echo "❌ ERROR: requirements.txt not found in project root"
    exit 1
fi

echo "📦 Installing dependencies..."
pip install --upgrade pip
pip install -r "$REQUIREMENTS_FILE"
echo "✅ Dependencies installed"
echo ""

# ---------------------------------------------
# STEP 3 — CHECK REQUIRED EXECUTABLES
# ---------------------------------------------
if [ ! -f "$VENV_DIR/bin/uvicorn" ]; then
    echo "❌ ERROR: uvicorn not found even after install"
    exit 1
fi

if [ ! -f "$VENV_DIR/bin/streamlit" ]; then
    echo "❌ ERROR: streamlit not found even after install"
    exit 1
fi

echo "🎉 Setup completed successfully!"
echo "You can now run:  ./start_services.sh"
