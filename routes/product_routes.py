from fastapi import APIRouter
from models import ProductModel
from database import product_collection 
from bson import ObjectId

router = APIRouter()

# ✅ CREATE PRODUCT
@router.post("/pyFastApi/v1/product/create")
def create_product(data: ProductModel):
    if len(data.images) > 5:
        return {"error": "Max 5 images allowed"}
    
    result = product_collection.insert_one(data.dict())
    return {
        "message": "Product created",
        "id": str(result.inserted_id)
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