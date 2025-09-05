from fastapi import FastAPI
from app.routes.product_route import router as product_router
from app.routes.category_route import router as category_router
from app.routes.brand_route import router as brand_router

app = FastAPI(title="Sevallo API")

app.include_router(product_router)
app.include_router(category_router)
app.include_router(brand_router)