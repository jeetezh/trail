from fastapi import FastAPI
from app.routers import users, services

app = FastAPI(
    title="My FastAPI Project",
    description="User data and services API",
    version="1.0.0"
)

app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(services.router, prefix="/services", tags=["Services"])


@app.get("/")
def root():
    return {"message": "Welcome to My FastAPI Project 🚀"}