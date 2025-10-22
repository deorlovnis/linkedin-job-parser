# in app/main.py
from fastapi import FastAPI
from app.api.router import router

app = FastAPI(
    title="LinkedIn Job Parser API",
    description="An API to asynchronously parse job data from LinkedIn URLs.",
    version="1.0.0"
)

app.include_router(router, prefix="/api")