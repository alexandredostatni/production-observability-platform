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

from fastapi import HTTPException

from application.database.mongo import check_connection


@app.get("/ready", tags=["Health"])
def readiness_check():

    try:
        check_connection()

        return {
            "status": "ready",
            "database": "connected"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail={
                "status": "not_ready",
                "database": "disconnected"
            }
        )