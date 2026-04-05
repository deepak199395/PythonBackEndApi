from fastapi import FastAPI
from routes.pin_routes import router as pin_router
from routes.product_routes import router as product_router
app = FastAPI()

app.include_router(pin_router)
app.include_router(product_router)
@app.get("/")
def home():
    return {"message": "LegalLens API running"}