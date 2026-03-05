from fastapi import FastAPI

from app.routers import api_v1

app = FastAPI(
    title="UniWise Gold API",
    description="AI-powered jewelry recommendation & customization backend",
    version="0.1.0",
)


@app.get("/health", tags=["system"])
def health_check() -> dict:
    return {"status": "ok"}


app.include_router(api_v1.router, prefix="/api/v1")
