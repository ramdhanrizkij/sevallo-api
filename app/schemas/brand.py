from pydantic import BaseModel
from uuid import UUID
from typing import Optional

class BrandCreate(BaseModel):
    name: str
    description: Optional[str]

class BrandUpdate(BaseModel):
    name: Optional[str]
    description: Optional[str]

class BrandOut(BaseModel):
    id: UUID
    name: str
    description: Optional[str]

    class Config:
        orm_mode = True
