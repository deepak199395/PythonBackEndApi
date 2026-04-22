from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.pin_routes import router as pin_router
from routes.product_routes import router as product_router
from routes.upload_routes import router as upload_router
from routes.ai_routes import router as ai_router
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
app = FastAPI()


# ✅ CORS CONFIG
origins=[
    "http://localhost:3000",  
    "http://127.0.0.1:3000",
    "https://shringaars.com"
]
############## new thing 
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,   # or ["*"] for testing
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(pin_router)
app.include_router(product_router)
app.include_router(upload_router)
app.include_router(ai_router)
@app.get("/")
def home():
    return {"message": "LegalLens API running"}