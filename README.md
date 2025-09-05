# Sevallo API

## Deskripsi
Sevallo API adalah RESTful API untuk manajemen produk, kategori, dan brand, dibangun dengan arsitektur repository-service pattern yang rapi dan modular, cocok untuk kebutuhan enterprise.

## Tech Stack
- **Python 3.10+**
- **FastAPI** (Web Framework)
- **SQLAlchemy** (ORM)
- **Alembic** (Database Migration)
- **PostgreSQL** (Database)
- **Pydantic** (Schema Validation)
- **python-dotenv** (Environment Variable)
- **Uvicorn** (ASGI Server)
- **requests** (HTTP Client untuk seeder)

## Struktur Folder
```
app/
  models/
  schemas/
  repositories/
  services/
  routes/
  db/
  seeders/
  main.py
migrations/
.env
alembic.ini
```

## Cara Menjalankan Project

### 1. Setup & Install Dependency
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```
Atau install manual:
```bash
pip install fastapi uvicorn sqlalchemy alembic psycopg2-binary python-dotenv requests
```

### 2. Konfigurasi Database
Edit file `.env`:
```
DATABASE_URL=postgresql://postgres:ramdhandev@localhost:5432/sevallo_db
```

### 3. Jalankan Migrasi Database
```bash
alembic upgrade head
```

### 4. Jalankan Seeder
```bash
python -m app.seeders.seed_category
python -m app.seeders.seed_brand
python -m app.seeders.seed_product
```

### 5. Jalankan Server FastAPI
```bash
uvicorn app.main:app --reload
```

### 6. Buka Dokumentasi Swagger
Akses di browser:
```
http://localhost:8000/docs
```

## Catatan
- Pastikan PostgreSQL sudah berjalan dan database sudah dibuat.
- Semua endpoint CRUD sudah tervalidasi dan error handling sesuai best practice.
- Struktur modular, mudah dikembangkan untuk kebutuhan enterprise.

---

Jika ada pertanyaan atau kendala, silakan kontak developer!
