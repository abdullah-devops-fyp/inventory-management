from fastapi import FastAPI

app = FastAPI(
    title="inventory-management",
    description="Inventory management REST API for Beta Development Team",
    version="1.0.0",
)


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "inventory-management",
    }


@app.get("/api/info")
def info():
    return {
        "name": "inventory-management",
        "description": "Inventory management REST API for Beta Development Team",
        "team": "Beta Development Team",
        "environment": "staging",
        "version": "1.0.0",
        "runtime": "python",
    }
