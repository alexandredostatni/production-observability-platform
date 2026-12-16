from fastapi import FastAPI

from application.api.routes import router


app = FastAPI(
    title="Production Observability Platform",
    description="Order Management API with New Relic and Datadog observability.",
    version="1.0.0"
)


app.include_router(router)


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "application": "production-observability-platform"
    }