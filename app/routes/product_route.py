
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from uuid import UUID
from typing import List, Optional
from app.schemas.product import ProductOut, ProductCreate, ProductUpdate
from app.services.product_service import ProductService
from app.repositories.product_repository import ProductRepository
from app.db.session import get_db

router = APIRouter(prefix="/products", tags=["Products"])

def get_product_service(db: Session = Depends(get_db)) -> ProductService:
    return ProductService(ProductRepository(db))

@router.get("/", response_model=List[ProductOut])
def list_products(
    page: int = Query(1, ge=1),
    pageSize: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    service: ProductService = Depends(get_product_service)
):
    return service.list_products(page=page, page_size=pageSize, search=search)

@router.get("/{product_id}", response_model=ProductOut)
def get_product(product_id: UUID, service: ProductService = Depends(get_product_service)):
    product = service.get_product(product_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return product

@router.post("/", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
def create_product(product_in: ProductCreate, service: ProductService = Depends(get_product_service)):
    return service.create_product(product_in)

@router.put("/{product_id}", response_model=ProductOut)
def update_product(product_id: UUID, product_in: ProductUpdate, service: ProductService = Depends(get_product_service)):
    product = service.update_product(product_id, product_in)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return product

@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: UUID, service: ProductService = Depends(get_product_service)):
    success = service.delete_product(product_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
