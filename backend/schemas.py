from pydantic import BaseModel, EmailStr
from typing import List, Optional

class UserCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    password: str
    gender: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

#  Product Schema (Used for nesting)
class ProductBase(BaseModel):
    id: int
    name: str
    price: float
    image_url: str
    category: Optional[str] = None

    class Config:
        from_attributes = True

class CartAdd(BaseModel):
    product_id: int
    quantity: int = 1

class CartItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    product: ProductBase  

    class Config:
        from_attributes = True

#.   QUANTITY PRODUCT
class CartUpdate(BaseModel):
    cart_item_id: int
    quantity: int

class FavoriteBase(BaseModel):
    product_id: int


class FavoriteResponse(FavoriteBase):
    id: int
    class Config:
        from_attributes = True
    