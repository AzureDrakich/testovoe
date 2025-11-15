from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.auth import router
from app.config import settings
from app.database import engine
from app.models.user import base

base.metadata.create_all(bind=engine)
app=FastAPI(
    title="Testovoe"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(router)
@app.get("/")
def root():
    return {"msg":"Auth api"}
