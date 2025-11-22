from fastapi import APIRouter, Body
from app.utils.storage import load_data, save_data
from app.services.habit_logic import (
    log_workout,
    generate_report
)

router = APIRouter()


# -------------------------------------------------------------------
# ADD HABIT LOG
# -------------------------------------------------------------------
@router.post("/habits/log")
def add_habit_log(
        habit: str = Body(...),
        status: str = Body(...),
        user_id: str = "default"
):
    log_workout(user_id, habit, status)
    return {"message": "Habit logged"}


# -------------------------------------------------------------------
# GET ALL LOGS
# -------------------------------------------------------------------
@router.get("/habits/logs")
def get_logs(user_id: str = "default"):
    db = load_data()
    return {"logs": db.get(user_id, [])}


# -------------------------------------------------------------------
# STATUS (Streak + 7-days stats)
# -------------------------------------------------------------------
@router.get("/habit/status")
def habit_status(user_id: str = "default"):
    report = generate_report(user_id)
    history = report["history"]

    last_7 = history[-7:]

    completed = sum(1 for h in last_7 if h["status"] == "Completed")
    skipped = sum(1 for h in last_7 if h["status"] == "Skipped")

    today = history[-1]["status"] if history else "None"

    return {
        "streak": report["streak"],
        "completed_last_7_days": completed,
        "skipped_last_7_days": skipped,
        "today_status": today
    }


# -------------------------------------------------------------------
# PREDICTION — Skip Probability
# -------------------------------------------------------------------
@router.get("/habit/predict")
def habit_predict(user_id: str = "default"):
    report = generate_report(user_id)
    return {
        "skip_probability": report["skip_probability"],
        "message": report["message"],
        "streak": report["streak"]
    }


# -------------------------------------------------------------------
# Full Report (optional)
# -------------------------------------------------------------------
@router.get("/habits/report")
def habit_full_report(user_id: str = "default"):
    return generate_report(user_id)
