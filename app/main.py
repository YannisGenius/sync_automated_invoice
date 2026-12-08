
from fastapi import FastAPI
from .routers import router


app = FastAPI(
    title="Automated Invoice API",
    description="REST API for automated invoice generation and management.",
    version="0.1.0",
)

app.include_router(router)
