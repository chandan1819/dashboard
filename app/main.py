from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(title="NSE Trading Assistant MVP", version="0.1.0")
app.include_router(router)
