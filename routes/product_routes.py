from fastapi import APIRouter
from models import ProductModel
from database import product_collection 
from bson import ObjectId
from datetime import datetime

router = APIRouter()

# ✅ CREATE PRODUCT
@router.post("/pyFastApi/v1/product/create")
def create_product(data: ProductModel):
    
    if len(data.images) > 5:
        return {"error": "Max 5 images allowed"}

    # convert to dict
    product_data = data.dict()

    # ✅ add date & time
    product_data["created_at"] = datetime.utcnow()

    # insert into DB
    result = product_collection.insert_one(product_data)

    # get inserted product
    created_product = product_collection.find_one({"_id": result.inserted_id})

    # convert ObjectId to string
    created_product["_id"] = str(created_product["_id"])

    return {
        "message": "Product created",
        "product": created_product
    }


# ✅ GET ALL PRODUCTS
@router.get("/pyFastApi/v1/product/all")
def get_all_products():
    products = []
    for item in product_collection.find():
        item["_id"] = str(item["_id"])
        products.append(item)
    return products

# ✅ GET SINGLE PRODUCT
@router.get("/pyFastApi/v1/product/{id}")
def get_single_product(id: str):
    product = product_collection.find_one({"_id": ObjectId(id)})
    
    if not product:
        return {"error": "Product not found"}
    
    product["_id"] = str(product["_id"])
    return product

# ✅ UPDATE PRODUCT
@router.put("/pyFastApi/v1/product/{id}")
def update_product(id: str, data: ProductModel):
    product_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": data.dict()}
    )
    return {"message": "Product updated"}

# ✅ DELETE PRODUCT
@router.delete("/pyFastApi/v1/product/{id}")
def delete_product(id: str):
    product_collection.delete_one({"_id": ObjectId(id)})
    return {"message": "Product deleted"}