# backend/app/main.py
from fastapi import FastAPI

app = FastAPI(title="KrishiMitra API")

@app.get("/")
def root():
    return {"status": "ok", "msg": "KrishiMitra backend running"}
