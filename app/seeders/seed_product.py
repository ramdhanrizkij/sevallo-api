import requests
import random
from app.db.session import SessionLocal
from app.models.product import Product
from app.models.brand import Brand
from app.models.category import Category

def fetch_dummy_products(limit=100):
    url = f"https://dummyjson.com/products?limit={limit}"
    response = requests.get(url)
    response.raise_for_status()
    return response.json()["products"]

def seed_products():
    db = SessionLocal()
    brands = db.query(Brand).all()
    categories = db.query(Category).all()
    brand_names = [b.name.lower() for b in brands]
    category_names = [c.name.lower() for c in categories]

    dummy_products = fetch_dummy_products(100)
    products = []
    for prod in dummy_products:
        # Mapping brand aman dari None
        brand_name = prod.get("brand") or ""
        brand = next((b for b in brands if b.name.lower() in brand_name.lower()), random.choice(brands))
        # Mapping kategori
        category = random.choice(categories)
        name = prod["title"]
        sku = prod["id"]
        price = prod["price"]
        stock = prod["stock"]
        description = prod["description"]
        products.append(Product(
            category_id=category.id,
            brand_id=brand.id,
            name=name,
            sku=f"SKU-{sku}",
            price=price,
            stock=stock,
            description=description
        ))
    db.add_all(products)
    db.commit()
    db.close()

if __name__ == "__main__":
    seed_products()
    print("Seeder 100 produk dari dummyjson berhasil dijalankan.")
