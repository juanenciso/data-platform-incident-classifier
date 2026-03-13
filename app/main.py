from fastapi import FastAPI

from app.api.routes import router
from app.db.session import create_db_and_tables

app = FastAPI(title="Data Platform Incident Classifier")


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


app.include_router(router)
