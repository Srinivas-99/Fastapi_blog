from  fastapi import FastAPI
from config import config

app = FastAPI(title = config.PROJECT_NAME, version = config.PROJECT_VERSION)


@app.get("/")
def read_root():
    return {"message": "Welcome to the Fast API blog"}