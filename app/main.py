from fastapi import FastAPI

from app.config import get_settings
from app.routers import product

settings = get_settings()

app = FastAPI(
    title="Product Description Agent",
    description="LangGraph agent with parallel fan-out and a quality loop.",
    version="1.0.0",
)

app.include_router(product.router)


@app.get("/health", tags=["meta"])
def health():
    return {
        "status": "ok",
        "model": settings.llm_model,
        "langsmith_tracing": settings.langsmith_tracing,
    }
