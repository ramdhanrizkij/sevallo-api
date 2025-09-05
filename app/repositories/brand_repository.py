from sqlalchemy.orm import Session
from app.models.brand import Brand
from typing import List, Optional
from uuid import UUID

class BrandRepository:
    def __init__(self, db: Session):
        self.db = db

    def get(self, brand_id: UUID) -> Optional[Brand]:
        return self.db.query(Brand).filter(Brand.id == brand_id).first()

    def list(self, page: int = 1, page_size: int = 10, search: Optional[str] = None) -> List[Brand]:
        query = self.db.query(Brand)
        if search:
            query = query.filter(Brand.name.ilike(f"%{search}%"))
        offset = (page - 1) * page_size
        return query.offset(offset).limit(page_size).all()

    def create(self, brand_in: dict) -> Brand:
        brand = Brand(**brand_in)
        self.db.add(brand)
        self.db.commit()
        self.db.refresh(brand)
        return brand

    def update(self, brand: Brand, brand_in: dict) -> Brand:
        for field, value in brand_in.items():
            setattr(brand, field, value)
        self.db.commit()
        self.db.refresh(brand)
        return brand

    def delete(self, brand: Brand) -> None:
        self.db.delete(brand)
        self.db.commit()
