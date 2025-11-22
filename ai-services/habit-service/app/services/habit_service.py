import requests
from ai_dashboard.config import HABIT_SERVICE_URL


# -------------------------------------------------------
# Get all logs
# -------------------------------------------------------
def get_logs(user_id="default"):
    try:
        res = requests.get(f"{HABIT_SERVICE_URL}/habits/logs?user_id={user_id}")
        return res.json().get("logs", [])
    except Exception as e:
        return {"error": str(e), "logs": []}


# -------------------------------------------------------
# Add a new habit entry
# -------------------------------------------------------
def add_log(habit, status, user_id="default"):
    try:
        res = requests.post(
            f"{HABIT_SERVICE_URL}/habits/log",
            json={"habit": habit, "status": status, "user_id": user_id},
            timeout=5
        )
        return res.json()
    except Exception as e:
        return {"error": str(e)}


# -------------------------------------------------------
# Get streak, last 7-day stats, today's status
# (Used for dashboard summary)
# -------------------------------------------------------
def habit_status(user_id="default"):
    try:
        res = requests.get(f"{HABIT_SERVICE_URL}/habit/status?user_id={user_id}")
        return res.json()
    except Exception as e:
        return {"error": str(e)}


# -------------------------------------------------------
# Get tomorrow's skip probability + motivation message
# (Used for AI Prediction card)
# -------------------------------------------------------
def habit_predict(user_id="default"):
    try:
        res = requests.get(f"{HABIT_SERVICE_URL}/habit/predict?user_id={user_id}")
        return res.json()
    except Exception as e:
        return {"error": str(e)}


# -------------------------------------------------------
# Full report (optional)
# -------------------------------------------------------
def habit_report(user_id="default"):
    try:
        res = requests.get(f"{HABIT_SERVICE_URL}/habits/report?user_id={user_id}")
        return res.json()
    except Exception as e:
        return {"error": str(e)}
