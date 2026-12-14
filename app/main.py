import json
import time
from fastapi import FastAPI, Request, Response
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

HTTP_REQUESTS_TOTAL = Counter(
    "http_requests_total",
    "Total number of HTTP requests",
    ["method", "route", "status"],
)
HTTP_REQUEST_DURATION_SECONDS = Histogram(
    "http_request_duration_seconds",
    "HTTP request duration in seconds",
    ["method", "route", "status"],
    buckets=(0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5),
)

app = FastAPI(
    title="inventory-management",
    description="Inventory management REST API for Beta Development Team",
    version="1.0.0",
)


@app.middleware("http")
async def metrics_and_logging_middleware(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    duration = time.perf_counter() - start
    route = request.url.path
    if route != "/metrics":
        status = str(response.status_code)
        HTTP_REQUESTS_TOTAL.labels(
            method=request.method, route=route, status=status
        ).inc()
        HTTP_REQUEST_DURATION_SECONDS.labels(
            method=request.method, route=route, status=status
        ).observe(duration)
        level = (
            "error"
            if response.status_code >= 500
            else "warn"
            if response.status_code >= 400
            else "info"
        )
        print(
            json.dumps(
                {
                    "level": level,
                    "service": "inventory-management",
                    "method": request.method,
                    "path": route,
                    "status": response.status_code,
                    "durationMs": round(duration * 1000, 2),
                }
            ),
            flush=True,
        )
    return response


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


@app.get("/metrics")
def metrics():
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)
