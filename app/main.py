from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="Day7 Background Task API")

app.include_router(router)