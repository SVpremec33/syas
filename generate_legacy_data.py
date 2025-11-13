import random
from datetime import datetime, timedelta
from pymongo import MongoClient
import os
from dotenv import load_dotenv
from faker import Faker

load_dotenv()
fake = Faker()

uri = os.getenv("MONGO_URI")
legacy_name = os.getenv("LEGACY_DB")
client = MongoClient(uri)
db = client[legacy_name]

# Очистим старую базу
for name in db.list_collection_names():
    db[name].drop()

print("🧹 Legacy DB очищена.")

# --- создаём коллекции ---
collections = {
    "users": [],
    "addresses": [],
    "products": [],
    "categories": [],
    "orders": [],
    "order_items": [],
    "payments": [],
    "shipments": [],
    "suppliers": [],
    "invoices": [],
    "warehouses": [],
    "stock": [],
    "employees": [],
    "departments": [],
    "customers": [],
    "reviews": [],
    "transactions": [],
    "logs": [],
    "audit_trail": [],
    "settings": []
}

# --- заполняем 100 документов в каждую коллекцию ---
for i in range(100):
    user_id = fake.uuid4()
    prod_id = fake.uuid4()
    order_id = fake.uuid4()

    collections["users"].append({
        "_id": user_id,
        "name": fake.name(),
        "email": fake.email(),
        "created_at": fake.date_time_this_year()
    })

    collections["products"].append({
        "_id": prod_id,
        "name": fake.word(),
        "category": random.choice(["Electronics", "Toys", "Books", "Clothing"]),
        "price": round(random.uniform(5, 500), 2),
        "supplier_id": fake.uuid4()
    })

    collections["orders"].append({
        "_id": order_id,
        "user_id": user_id,
        "created_at": fake.date_time_this_year(),
        "status": random.choice(["Pending", "Shipped", "Delivered"]),
        "total": round(random.uniform(20, 2000), 2)
    })

    collections["transactions"].append({
        "order_id": order_id,
        "amount": round(random.uniform(10, 2000), 2),
        "timestamp": fake.date_time_between(start_date='-5y'),
        "status": random.choice(["success", "failed", "pending"])
    })

    collections["reviews"].append({
        "product_id": prod_id,
        "user_id": user_id,
        "rating": random.randint(1, 5),
        "comment": fake.sentence(),
        "created_at": datetime.now()
    })

for name, docs in collections.items():
    if docs:
        db[name].insert_many(docs)
        print(f"✅ Создана коллекция '{name}' ({len(docs)} документов)")

print("🎉 Legacy база успешно заполнена тестовыми данными!")