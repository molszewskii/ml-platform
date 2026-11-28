from fastapi import FastAPI
from app.api.routes import health, datasets

app = FastAPI(
    title="ML Platform",
    description="Platform for training and evaluating machine learning models",
    version="0.1.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to ML Platform!",
        "status": "running"
    }


app.include_router(health.router)
app.include_router(datasets.router)