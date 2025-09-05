from pydantic import BaseModel, Field
from decimal import Decimal
from uuid import UUID
from typing import Optional

class ProductBase(BaseModel):
    category_id: UUID
    brand_id: UUID
    name: str
    sku: Optional[str]
    price: Decimal
    stock: Optional[int] = 0
    description: Optional[str]

class ProductCreate(ProductBase):
    pass

class ProductUpdate(ProductBase):
    pass

class CategoryOut(BaseModel):
    id: UUID
    name: str
    description: Optional[str]

    class Config:
        orm_mode = True

class BrandOut(BaseModel):
    id: UUID
    name: str
    description: Optional[str]

    class Config:
        orm_mode = True

class ProductOut(ProductBase):
    id: UUID
    category: CategoryOut
    brand: BrandOut

    class Config:
        orm_mode = True
