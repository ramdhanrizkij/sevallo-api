from app.db.session import SessionLocal
from app.models.category import Category

def seed_categories():
    db = SessionLocal()
    categories = [
        Category(name="Elektronik", description="Produk elektronik dan gadget"),
        Category(name="Fashion", description="Pakaian dan aksesoris fashion"),
        Category(name="Kesehatan", description="Produk kesehatan dan kecantikan"),
        Category(name="Rumah Tangga", description="Perlengkapan rumah tangga"),
        Category(name="Olahraga", description="Peralatan dan perlengkapan olahraga"),
    ]
    db.add_all(categories)
    db.commit()
    db.close()

if __name__ == "__main__":
    seed_categories()
    print("Seeder kategori berhasil dijalankan.")
