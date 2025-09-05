from app.db.session import SessionLocal
from app.models.brand import Brand
from app.models.category import Category

def seed_brands():
    db = SessionLocal()
    # Ambil semua kategori
    categories = db.query(Category).all()
    category_map = {cat.name: cat.id for cat in categories}

    # Brand per kategori
    brand_data = [
        # Elektronik
        ("Elektronik", [
            "Samsung", "Sony", "Apple", "LG", "Philips", "Panasonic", "Sharp", "Toshiba", "Xiaomi", "Oppo"
        ]),
        # Fashion
        ("Fashion", [
            "Nike", "Adidas", "Puma", "Reebok", "Levi's", "Gucci", "Prada", "Zara", "H&M", "Uniqlo"
        ]),
        # Kesehatan
        ("Kesehatan", [
            "Unilever", "Garnier", "Wardah", "Emina", "Vaseline", "Nivea", "Sensodyne", "Pepsodent", "Lifebuoy", "Betadine"
        ]),
        # Rumah Tangga
        ("Rumah Tangga", [
            "Philips", "LG", "Sharp", "Panasonic", "Miyako", "Maspion", "Oxone", "Cosmos", "Sanken", "Electrolux"
        ]),
        # Olahraga
        ("Olahraga", [
            "Nike", "Adidas", "Puma", "Reebok", "Yonex", "Li-Ning", "Molten", "Specs", "Umbro", "New Balance"
        ]),
    ]

    brands = []
    used_names = set()
    for cat_name, brand_names in brand_data:
        cat_id = category_map.get(cat_name)
        for name in brand_names:
            if name not in used_names:
                brands.append(Brand(name=name, description=f"Brand {name} untuk kategori {cat_name}"))
                used_names.add(name)

    # Tambah brand random agar total 50
    extra_brands = [
        "Casio", "Rolex", "Canon", "Fujifilm", "Asus", "Acer", "Dell", "HP", "Lenovo", "Microsoft"
    ]
    for name in extra_brands:
        brands.append(Brand(name=name, description=f"Brand {name} tambahan"))

    db.add_all(brands)
    db.commit()
    db.close()

if __name__ == "__main__":
    seed_brands()
    print("Seeder 50 brand berhasil dijalankan.")
