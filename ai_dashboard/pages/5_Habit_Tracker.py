import streamlit as st
import pandas as pd

from ai_dashboard.services.habit_api import (
    get_logs,
    add_log,
    habit_status,
    habit_predict
)

st.title("📊 Habit Tracker")
st.write("Track your daily fitness habits, logs, progress & AI predictions.")


# ==================================================================
# Add Log
# ==================================================================
st.subheader("📝 Add New Habit Log")

col1, col2 = st.columns(2)

with col1:
    habit = st.text_input("Habit (Running, Yoga, Steps)")

with col2:
    status = st.selectbox("Status", ["Completed", "Skipped", "Partial"])

if st.button("Add Log"):
    if not habit:
        st.warning("Please enter a habit.")
    else:
        add_log(habit, status)
        st.success("Log added!")
        st.rerun()


# ==================================================================
# Logs Table
# ==================================================================
st.subheader("📅 Habit History")

logs = get_logs()

if not logs:
    st.info("No logs yet")
else:
    df = pd.DataFrame(logs)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.sort_values("date", ascending=False)
    df["date"] = df["date"].dt.strftime("%Y-%m-%d %H:%M")

    st.dataframe(df, use_container_width=True)


# ==================================================================
# Summary
# ==================================================================
st.subheader("📈 Summary (Last 7 Days)")

summary = habit_status()

if "error" in summary:
    st.error(summary["error"])
else:
    c1, c2, c3 = st.columns(3)

    c1.metric("Streak", summary.get("streak", 0))
    c2.metric("Completed", summary.get("completed_last_7_days", 0))
    c3.metric("Skipped", summary.get("skipped_last_7_days", 0))

    st.write(f"**Today's Status:** {summary.get('today_status', 'None')}")


# ==================================================================
# AI Prediction
# ==================================================================
st.subheader("🤖 AI Prediction — Will You Skip Tomorrow?")

pred = habit_predict()

if "error" in pred:
    st.error(pred["error"])
else:
    prob = pred.get("skip_probability", 0)
    streak = pred.get("streak")
    msg = pred.get("message")

    c1, c2 = st.columns(2)
    c1.metric("Skip Probability", f"{prob*100:.1f}%")
    c2.metric("Current Streak", streak)

    st.info(msg)
