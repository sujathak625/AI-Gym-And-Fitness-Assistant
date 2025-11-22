# 🏋️ AI Gym & Fitness Assistant

A complete **microservices-based fitness platform** featuring AI pose detection, diet planning, habit tracking with AI skip-probability prediction, IoT equipment streaming, gym finder, and a unified Streamlit dashboard. All backend services run independently using **FastAPI**, orchestrated via a single UI.

---

## 📋 Table of Contents
- Project Overview
- Prerequisites
- Installation (using install.sh)
- Project Structure
- How to Run
- Features & Testing
- Configuration
- Mandatory Python Packages (NEW)

---

## 🌟 Project Overview

| Module | Description |
|--------|-------------|
| 🏋️ AI Pose Detector | Real-time exercise form detection |
| 💬 AI Chat Assistant | Fitness + general LLM assistant |
| 🥗 Diet Planner | Personalized diet plans using LLM |
| 📊 Habit Tracker | Habit logs + streaks + AI skip prediction |
| 🚴 IoT Smart Gym Dashboard | MQTT-based equipment telemetry |
| 🏢 Gym Recommender | Find gyms by price & location |
| 🎛️ Streamlit Dashboard | Unified UI |

---

## ⚙️ Prerequisites
- **Python 3.10 only** (strict requirement)
- macOS / Linux / Windows
- **Mosquitto MQTT Broker**
- Git

---

## 📦 Installation (Using `install.sh`)

This project provides an automated installer that sets up everything.

### 1️⃣ Run installer
```bash
chmod +x install.sh
./install.sh  # only for first time after clone

# Then everytime run only this from root folder
./start_service.sh
````

This will run mosquito, services and stream lit and browser will open up

Configuration

Edit:

ai_dashboard/config.py


Set service URLs:

POSE_SERVICE_URL  = "http://127.0.0.1:8000"
DIET_SERVICE_URL  = "http://127.0.0.1:8100"
HABIT_SERVICE_URL = "http://127.0.0.1:8200"
CHAT_SERVICE_URL  = "http://127.0.0.1:8300"
IOT_SERVICE_URL   = "http://127.0.0.1:8500"
GYM_SERVICE_URL   = "http://127.0.0.1:8600"

#### Mandatory packages

## 📦 Mandatory Python Packages (Table Format)

Below is the **complete dependency list**, organized into tables for easier readability.

---

### 🧱 Core Frameworks
| Package | Version |
|--------|---------|
| fastapi | 0.110.0 |
| starlette | 0.36.3 |
| uvicorn | 0.29.0 |
| anyio | 4.11.0 |
| h11 | 0.16.0 |
| httpx | 0.28.1 |
| httpcore | 1.0.9 |

---

### 🎛️ Streamlit & UI Libraries
| Package | Version |
|--------|---------|
| streamlit | 1.32.0 |
| altair | 5.5.0 |
| plotly | 5.19.0 |
| pydeck | 0.9.1 |
| rich | 13.9.4 |
| blinker | 1.9.0 |
| tornado | 6.5.2 |

---

### 🤖 AI / ML / NLP / Transformers
| Package | Version |
|--------|---------|
| torch | 2.9.1 |
| torchvision | 0.24.1 |
| torchaudio | 2.9.1 |
| transformers | 4.57.1 |
| accelerate | 1.11.0 |
| tokenizers | 0.22.1 |
| sentencepiece | 0.2.1 |
| safetensors | 0.7.0 |
| huggingface-hub | 0.36.0 |
| textblob | 0.17.1 |
| nltk | 3.9.1 |

---

### 🎥 Computer Vision & Pose Detection
| Package | Version |
|--------|---------|
| mediapipe | 0.10.8 |
| opencv-contrib-python | 4.8.1.78 |
| opencv-python-headless | 4.8.1.78 |

---

### 📡 IoT / MQTT
| Package | Version |
|--------|---------|
| paho-mqtt | 2.1.0 |

---

### 📊 Data Processing & Math
| Package | Version |
|--------|---------|
| numpy | 1.26.4 |
| pandas | 2.2.2 |
| pyarrow | 22.0.0 |
| python-dateutil | 2.9.0.post0 |
| pytz | 2025.2 |
| sympy | 1.14.0 |
| mpmath | 1.3.0 |

---

### 🧰 Utilities & System Tools
| Package | Version |
|--------|---------|
| psutil | 7.1.3 |
| tqdm | 4.67.1 |
| filelock | 3.20.0 |
| packaging | 23.2 |
| tenacity | 8.5.0 |
| requests | 2.31.0 |
| urllib3 | 2.5.0 |
| GitPython | 3.1.45 |
| gitdb | 4.0.12 |

---

### 📝 JSON, YAML, Parsing, Validation
| Package | Version |
|--------|---------|
| PyYAML | 6.0.3 |
| pydantic | 1.10.13 |
| jsonschema | 4.25.1 |
| referencing | 0.37.0 |
| regex | 2025.11.3 |
| mdurl | 0.1.2 |
| markdown-it-py | 4.0.0 |

---

### 🎨 Text, Markdown & Formatting
| Package | Version |
|--------|---------|
| Pygments | 2.19.2 |
| pyparsing | 3.2.5 |
| charset-normalizer | 3.4.4 |
| six | 1.17.0 |

---

### 🔣 Low-Level / Math / System
| Package | Version |
|--------|---------|
| cffi | 2.0.0 |
| pycparser | 2.23 |
| attrs | 25.4.0 |
| rpds-py | 0.29.0 |

---

### 🔊 Audio / Microphone Input
| Package | Version |
|--------|---------|
| sounddevice | 0.5.3 |

---

### 🧪 Testing
| Package | Version |
|--------|---------|
| pytest | 9.0.1 |
| pytest-asyncio | 1.3.0 |

---

### 🗂️ Miscellaneous & Support
| Package | Version |
|--------|---------|
| pillow | 10.4.0 |
| fonttools | 4.60.1 |
| flatbuffers | 25.9.23 |
| fsspec | 2025.10.0 |
| setuptools | 80.9.0 |
| pip | 25.3 |

---

✔️ All tables above can be pasted directly into your README for clean dependency documentation.

# AI-Gym-And-Fitness-Assistant
