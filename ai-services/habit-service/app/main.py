from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.services.habit_routes import router as habit_router

app = FastAPI(
    title="Habit Service",
    version="1.0"
)

# Allow Streamlit / Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(habit_router)


@app.get("/health")
def health():
    return {"status": "ok"}
