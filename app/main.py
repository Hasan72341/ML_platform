from fastapi import FastAPI
from app.db.base import Base
from app.db.session import engine
from app.api import auth, features, predict

Base.metadata.create_all(bind=engine)

app = FastAPI(title="ML Platform Backend")

app.include_router(auth.router)
app.include_router(features.router)
app.include_router(predict.router)
