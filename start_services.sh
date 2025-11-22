#!/bin/bash

# =============================================
#  AUTO-DETECT PROJECT ROOT
# =============================================
BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
VENV_DIR="$BASE_DIR/.venv"
VENV_BIN="$VENV_DIR/bin"

# Expected executables
PYTHON_BIN=$(which python3.10 || which python3)
REQUIREMENTS_FILE="$BASE_DIR/requirements.txt"

UVICORN_PATH="$VENV_BIN/uvicorn"
STREAMLIT_PATH="$VENV_BIN/streamlit"

# Mosquitto config
MOSQUITTO_CONF="/usr/local/etc/mosquitto/mosquitto.conf"

# =============================================
#  STEP 1 — CHECK & CREATE VENV IF MISSING
# =============================================
echo "🔍 Checking virtual environment..."

if [ ! -d "$VENV_DIR" ]; then
    echo "❌ No virtual environment found."
    echo "⚙️ Creating .venv using: $PYTHON_BIN"

    $PYTHON_BIN -m venv "$VENV_DIR"

    if [ $? -ne 0 ]; then
        echo "❌ Failed to create virtual environment"
        exit 1
    fi

    echo "✅ Virtual environment created."
else
    echo "🟢 Virtual environment exists."
fi

# Activate venv
source "$VENV_BIN/activate"
echo "🟢 Virtual environment activated."

# =============================================
#  STEP 2 — INSTALL DEPENDENCIES IF NEEDED
# =============================================
echo "🔍 Checking dependencies..."

if [ ! -f "$UVICORN_PATH" ] || [ ! -f "$STREAMLIT_PATH" ]; then
    echo "📦 Installing dependencies from requirements.txt..."

    pip install --upgrade pip
    pip install -r "$REQUIREMENTS_FILE"

    echo "✅ Dependencies installed."
else
    echo "🟢 Dependencies already installed."
fi

# Final check
if [ ! -f "$UVICORN_PATH" ]; then
    echo "❌ uvicorn is missing after installation"
    exit 1
fi

if [ ! -f "$STREAMLIT_PATH" ]; then
    echo "❌ streamlit is missing after installation"
    exit 1
fi

# =============================================
#  UTILITY: KILL PORT IF OCCUPIED
# =============================================
kill_port() {
    PORT=$1
    PID=$(lsof -ti tcp:$PORT)

    if [ -n "$PID" ]; then
        echo "⚠️ Port $PORT busy (PID $PID). Killing..."
        kill -9 $PID
    else
        echo "🟢 Port $PORT free."
    fi
}

# =============================================
#  START MICROSERVICE
# =============================================
start_service() {
    local folder=$1
    local port=$2
    local name=$3
    local reload_flag=$4

    echo ""
    echo "--------------------------------------------------"
    echo "▶️ Starting $name on port $port"
    echo "--------------------------------------------------"

    kill_port "$port"

    cd "$BASE_DIR/ai-services/$folder" || exit

    if [ "$reload_flag" == "YES" ]; then
        $UVICORN_PATH app.main:app --reload --host 0.0.0.0 --port "$port" &
    else
        $UVICORN_PATH app.main:app --host 0.0.0.0 --port "$port" &
    fi

    echo "🟢 $name running on $port"
}

# =============================================
#  MOSQUITTO
# =============================================
echo ""
echo "--------------------------------------------------"
echo "🔌 Restarting Mosquitto"
echo "--------------------------------------------------"

pkill -f mosquitto 2>/dev/null || true
sleep 1

mosquitto -c "$MOSQUITTO_CONF" &
echo "🟢 Mosquitto running."

# =============================================
#  START ALL MICROSERVICES
# =============================================
start_service "pose-service"   8000 "Pose Detection Service"       YES
start_service "diet-service"   8100 "Diet Planner Service"         YES
start_service "habit-service"  8200 "Habit Tracker Service"        YES
start_service "chat-service"   8300 "Chat Assistant Service"       NO
start_service "iot-service"    8500 "IoT Smart Gym Service"        YES
start_service "gym-service"    8600 "Gym Recommender Service"      YES

# =============================================
#  STREAMLIT (FOREGROUND)
# =============================================
echo ""
echo "--------------------------------------------------"
echo "📺 Launching Streamlit Dashboard"
echo "--------------------------------------------------"

cd "$BASE_DIR"
PYTHONPATH="$BASE_DIR" $STREAMLIT_PATH run ai_dashboard/Home.py
