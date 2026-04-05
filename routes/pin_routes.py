from fastapi import APIRouter
from models import PinModel
from database import pin_collection

router = APIRouter()

# ✅ CREATE PIN
@router.post("/create-pin")
def create_pin(data: PinModel):
    result = pin_collection.insert_one(data.dict())
    return {"message": "PIN created", "id": str(result.inserted_id)}


# ✅ GET ALL PINS
@router.get("/get-pins")
def get_pins():
    pins = []
    for pin in pin_collection.find():
        pin["_id"] = str(pin["_id"])
        pins.append(pin)
    return pins


# ✅ UPDATE PIN
@router.put("/update-pin/{id}")
def update_pin(id: str, data: PinModel):
    pin_collection.update_one(
        {"_id": __import__("bson").ObjectId(id)},
        {"$set": data.dict()}
    )
    return {"message": "PIN updated"}


# ✅ DELETE PIN
@router.delete("/delete-pin/{id}")
def delete_pin(id: str):
    pin_collection.delete_one(
        {"_id": __import__("bson").ObjectId(id)}
    )
    return {"message": "PIN deleted"}