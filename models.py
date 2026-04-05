from pydantic import BaseModel,EmailStr

class PinModel(BaseModel):
    name: str
    email: EmailStr
    phone: str
    city: str
    pin: str

from typing import List

class ProductModel(BaseModel):
    name: str
    main_image: str
    images: List[str]
    price: float
    description: str
    price_after_discount: float


