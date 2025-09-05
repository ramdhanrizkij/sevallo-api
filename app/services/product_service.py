from app.repositories.product_repository import ProductRepository
from app.schemas.product import ProductCreate, ProductUpdate
from app.models.product import Product
from typing import List, Optional
from uuid import UUID

class ProductService:
    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def get_product(self, product_id: UUID) -> Optional[Product]:
        return self.repository.get(product_id)

    def list_products(self, page: int = 1, page_size: int = 10, search: Optional[str] = None) -> List[Product]:
        return self.repository.list(page=page, page_size=page_size, search=search)

    def create_product(self, product_in: ProductCreate) -> Product:
        return self.repository.create(product_in)

    def update_product(self, product_id: UUID, product_in: ProductUpdate) -> Optional[Product]:
        product = self.repository.get(product_id)
        if not product:
            return None
        return self.repository.update(product, product_in)

    def delete_product(self, product_id: UUID) -> bool:
        product = self.repository.get(product_id)
        if not product:
            return False
        self.repository.delete(product)
        return True
