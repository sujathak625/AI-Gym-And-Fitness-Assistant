import requests
from ai_dashboard.config import HABIT_SERVICE_URL


def get_logs(user_id="default"):
    try:
        r = requests.get(f"{HABIT_SERVICE_URL}/habits/logs?user_id={user_id}")
        return r.json().get("logs", [])
    except Exception as e:
        return {"error": str(e)}


def add_log(habit, status, user_id="default"):
    try:
        r = requests.post(
            f"{HABIT_SERVICE_URL}/habits/log",
            json={"habit": habit, "status": status, "user_id": user_id}
        )
        return r.json()
    except Exception as e:
        return {"error": str(e)}


def habit_status(user_id="default"):
    try:
        r = requests.get(f"{HABIT_SERVICE_URL}/habit/status?user_id={user_id}")
        return r.json()
    except Exception as e:
        return {"error": str(e)}


def habit_predict(user_id="default"):
    try:
        r = requests.get(f"{HABIT_SERVICE_URL}/habit/predict?user_id={user_id}")
        return r.json()
    except Exception as e:
        return {"error": str(e)}


def habit_report(user_id="default"):
    try:
        r = requests.get(f"{HABIT_SERVICE_URL}/habits/report?user_id={user_id}")
        return r.json()
    except Exception as e:
        return {"error": str(e)}
