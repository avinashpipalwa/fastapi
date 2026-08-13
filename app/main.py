from fastapi import FastAPI

from app.routes import items

app = FastAPI(
    title="FastAPI + Pydantic + Redis Backend",
    description="An end-to-end backend project demonstrating FastAPI, Pydantic v2, and Redis.",
    version="1.0.0",
)

app.include_router(items.router)


@app.get("/", tags=["health"])
def health_check():
    return {"status": "ok", "message": "FastAPI + Redis backend is running"}
