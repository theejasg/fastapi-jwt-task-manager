from fastapi import FastAPI
from .database import engine
from .database import engine
from . import models
from .routers import users, tasks

app = FastAPI()



app.include_router(users.router)
app.include_router(tasks.router)

@app.get("/")
def home():
    return {"message": "FastAPI is running 🚀"}


@app.get("/db-test")
def db_test():
    connection = engine.connect()
    return {"status": "Database connected successfully"}
