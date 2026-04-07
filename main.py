from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.pin_routes import router as pin_router
from routes.product_routes import router as product_router
app = FastAPI()


# ✅ CORS CONFIG
origins=[
    "http://localhost:3000",  
    "http://127.0.0.1:3000",
    "https://shringaars.com"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,   # or ["*"] for testing
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(pin_router)
app.include_router(product_router)
@app.get("/")
def home():
    return {"message": "LegalLens API running"}