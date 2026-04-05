from pydantic import BaseModel,EmailStr

class PinModel(BaseModel):
    name: str
    email: EmailStr
    phone: str
    city: str
    pin: str