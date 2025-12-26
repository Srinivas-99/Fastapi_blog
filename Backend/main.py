from  fastapi import FastAPI

app = FastAPI(title = "Fast API blog", version = "1.0.0")


@app.get("/")
def read_root():
    return {"message": "Welcome to the Fast API blog"}