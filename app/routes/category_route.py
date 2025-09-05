from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from uuid import UUID
from typing import List, Optional
from app.db.session import get_db
from app.repositories.category_repository import CategoryRepository
from app.schemas.category import CategoryCreate, CategoryUpdate, CategoryOut

router = APIRouter(prefix="/categories", tags=["Categories"])

def get_category_repository(db: Session = Depends(get_db)) -> CategoryRepository:
    return CategoryRepository(db)

@router.get("/", response_model=List[CategoryOut])
def list_categories(
    page: int = Query(1, ge=1),
    pageSize: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    repo: CategoryRepository = Depends(get_category_repository)
):
    return repo.list(page=page, page_size=pageSize, search=search)

@router.get("/{category_id}", response_model=CategoryOut)
def get_category(category_id: UUID, repo: CategoryRepository = Depends(get_category_repository)):
    category = repo.get(category_id)
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
    return category

@router.post("/", response_model=CategoryOut, status_code=status.HTTP_201_CREATED)
def create_category(category_in: CategoryCreate, repo: CategoryRepository = Depends(get_category_repository)):
    return repo.create(category_in.dict())

@router.put("/{category_id}", response_model=CategoryOut)
def update_category(category_id: UUID, category_in: CategoryUpdate, repo: CategoryRepository = Depends(get_category_repository)):
    category = repo.get(category_id)
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
    return repo.update(category, category_in.dict(exclude_unset=True))

@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(category_id: UUID, repo: CategoryRepository = Depends(get_category_repository)):
    category = repo.get(category_id)
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
    repo.delete(category)
