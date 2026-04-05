from fastapi import FastAPI
from routes.pin_routes import router as pin_router

app = FastAPI()

app.include_router(pin_router)

@app.get("/")
def home():
    return {"message": "LegalLens API running"}