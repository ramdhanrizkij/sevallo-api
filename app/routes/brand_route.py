from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from uuid import UUID
from typing import List, Optional
from app.db.session import get_db
from app.repositories.brand_repository import BrandRepository
from app.schemas.brand import BrandCreate, BrandUpdate, BrandOut

router = APIRouter(prefix="/brands", tags=["Brands"])

def get_brand_repository(db: Session = Depends(get_db)) -> BrandRepository:
    return BrandRepository(db)

@router.get("/", response_model=List[BrandOut])
def list_brands(
    page: int = Query(1, ge=1),
    pageSize: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    repo: BrandRepository = Depends(get_brand_repository)
):
    return repo.list(page=page, page_size=pageSize, search=search)

@router.get("/{brand_id}", response_model=BrandOut)
def get_brand(brand_id: UUID, repo: BrandRepository = Depends(get_brand_repository)):
    brand = repo.get(brand_id)
    if not brand:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Brand not found")
    return brand

@router.post("/", response_model=BrandOut, status_code=status.HTTP_201_CREATED)
def create_brand(brand_in: BrandCreate, repo: BrandRepository = Depends(get_brand_repository)):
    return repo.create(brand_in.dict())

@router.put("/{brand_id}", response_model=BrandOut)
def update_brand(brand_id: UUID, brand_in: BrandUpdate, repo: BrandRepository = Depends(get_brand_repository)):
    brand = repo.get(brand_id)
    if not brand:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Brand not found")
    return repo.update(brand, brand_in.dict(exclude_unset=True))

@router.delete("/{brand_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_brand(brand_id: UUID, repo: BrandRepository = Depends(get_brand_repository)):
    brand = repo.get(brand_id)
    if not brand:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Brand not found")
    repo.delete(brand)
