from fastapi import FastAPI
from routes_analytics import router

app = FastAPI(
    title="Performance Analytics API",
    version="1.0.0",
    description="Combines data and formula APIs to compute analytics metrics."
)

app.include_router(router)
