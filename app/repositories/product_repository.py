from sqlalchemy.orm import Session
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate
from typing import List, Optional
from uuid import UUID

class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    def get(self, product_id: UUID) -> Optional[Product]:
        return self.db.query(Product).filter(Product.id == product_id).first()

    def list(self, page: int = 1, page_size: int = 10, search: Optional[str] = None):
        from app.models.category import Category
        from app.models.brand import Brand
        query = self.db.query(Product, Category, Brand)
        query = query.join(Category, Product.category_id == Category.id)
        query = query.join(Brand, Product.brand_id == Brand.id)
        if search:
            query = query.filter(
                (Product.name.ilike(f"%{search}%")) |
                (Category.name.ilike(f"%{search}%"))
            )
        offset = (page - 1) * page_size
        results = query.offset(offset).limit(page_size).all()
        products = []
        for product, category, brand in results:
            prod_dict = product.__dict__.copy()
            prod_dict["category"] = category
            prod_dict["brand"] = brand
            products.append(prod_dict)
        return products

    def create(self, product_in: ProductCreate) -> Product:
        product = Product(**product_in.dict())
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product

    def update(self, product: Product, product_in: ProductUpdate) -> Product:
        for field, value in product_in.dict(exclude_unset=True).items():
            setattr(product, field, value)
        self.db.commit()
        self.db.refresh(product)
        return product

    def delete(self, product: Product) -> None:
        self.db.delete(product)
        self.db.commit()
