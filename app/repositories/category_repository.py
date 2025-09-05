from sqlalchemy.orm import Session
from app.models.category import Category
from typing import List, Optional
from uuid import UUID

class CategoryRepository:
    def __init__(self, db: Session):
        self.db = db

    def get(self, category_id: UUID) -> Optional[Category]:
        return self.db.query(Category).filter(Category.id == category_id).first()

    def list(self, page: int = 1, page_size: int = 10, search: Optional[str] = None) -> List[Category]:
        query = self.db.query(Category)
        if search:
            query = query.filter(Category.name.ilike(f"%{search}%"))
        offset = (page - 1) * page_size
        return query.offset(offset).limit(page_size).all()

    def create(self, category_in: dict) -> Category:
        category = Category(**category_in)
        self.db.add(category)
        self.db.commit()
        self.db.refresh(category)
        return category

    def update(self, category: Category, category_in: dict) -> Category:
        for field, value in category_in.items():
            setattr(category, field, value)
        self.db.commit()
        self.db.refresh(category)
        return category

    def delete(self, category: Category) -> None:
        self.db.delete(category)
        self.db.commit()
