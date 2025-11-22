from datetime import datetime, timedelta
from app.utils.storage import load_data, save_data


# ----------------------------------------------------------
# Convert Completed/Partial/Skipped into score
# ----------------------------------------------------------
def status_to_bool(status: str):
    status = status.lower()
    if status == "completed":
        return 1
    if status == "partial":
        return 0.5
    return 0


# ----------------------------------------------------------
# Calculate streak based on recent logs
# ----------------------------------------------------------
def calculate_streak(history):
    streak = 0
    history_sorted = sorted(history, key=lambda x: x["date"], reverse=True)
    last_date = None

    for entry in history_sorted:
        date = datetime.fromisoformat(entry["date"]).date()
        worked = status_to_bool(entry["status"])

        if last_date is None:
            last_date = date

        if last_date == date and worked:
            streak += worked
        elif (last_date - date).days == 1 and worked:
            streak += worked
        else:
            break

        last_date = date

    return round(streak, 1)


# ----------------------------------------------------------
# Predict skip probability
# ----------------------------------------------------------
def predict_skip_probability(history):
    if len(history) < 3:
        return 0.40

    cutoff = datetime.now() - timedelta(days=30)
    recent = [h for h in history if datetime.fromisoformat(h["date"]) >= cutoff]

    last_week = recent[-7:] if len(recent) >= 7 else recent

    worked_values = [status_to_bool(h["status"]) for h in last_week]
    skips = sum(1 for w in worked_values if w == 0)
    partials = sum(1 for w in worked_values if w == 0.5)

    streak = calculate_streak(history)

    if skips >= 4:
        return 0.85
    if skips == 3:
        return 0.75
    if partials >= 3:
        return 0.55
    if streak >= 4:
        return 0.20
    if streak == 0:
        return 0.60

    return 0.50


def motivational_message(prob):
    if prob > 0.8:
        return "⚠ You’ve missed several days. Try 5 minutes today ❤️"
    if prob > 0.6:
        return "Let's get back on track 💪"
    if prob > 0.4:
        return "You're doing fine — stay consistent ✨"
    return "🔥 Amazing streak! Keep going!"


# ----------------------------------------------------------
# LOG WORKOUT
# ----------------------------------------------------------
def log_workout(user_id, habit, status):
    db = load_data()

    if user_id not in db:
        db[user_id] = []

    db[user_id].append({
        "habit": habit,
        "status": status,
        "date": datetime.now().isoformat()
    })

    save_data(db)
    return True


# ----------------------------------------------------------
# Generate full report
# ----------------------------------------------------------
def generate_report(user_id):
    db = load_data()
    history = db.get(user_id, [])

    if not history:
        return {
            "user_id": user_id,
            "streak": 0,
            "skip_probability": 0.5,
            "message": "Start your habit journey! 💪",
            "history": []
        }

    streak = calculate_streak(history)
    prob = predict_skip_probability(history)
    msg = motivational_message(prob)

    return {
        "user_id": user_id,
        "streak": streak,
        "skip_probability": round(prob, 2),
        "message": msg,
        "history": history
    }
