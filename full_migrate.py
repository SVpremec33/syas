# full_migration.py
import os
from pymongo import MongoClient
from dotenv import load_dotenv

import hashlib
import json

def calculate_checksum(doc):
    # Создаем копию документа без _id
    doc_copy = doc.copy()
    doc_copy.pop("_id", None)
    # Считаем md5 контрольную сумму
    return hashlib.md5(json.dumps(doc_copy, sort_keys=True, default=str).encode()).hexdigest()
load_dotenv()



uri = os.getenv("MONGO_URI")
legacy_name = os.getenv("LEGACY_DB")
new_name = os.getenv("NEW_DB")

client = MongoClient(uri)
legacy_db = client[legacy_name]
new_db = client[new_name]

print("📋 Проверяем, что есть в legacy_db:")
for name in legacy_db.list_collection_names():
    count = legacy_db[name].count_documents({})
    print(f"Коллекция '{name}' — {count} документов")

if not legacy_db.list_collection_names():   
    print("⚠️ В legacy_db нет коллекций!")



def full_migrate():
    collections = legacy_db.list_collection_names()
    for coll_name in collections:
        print(f"🔹 Migrating collection: {coll_name}")
        legacy_coll = legacy_db[coll_name]
        new_coll = new_db[coll_name]

        new_coll.drop()  # очистить старую коллекцию, если есть
        batch = []
        for doc in legacy_coll.find({}):
            doc["_migrated_at"] = "full_load"
            batch.append(doc)
            if len(batch) >= 500:
                new_coll.insert_many(batch)
                batch = []
        if batch:
            new_coll.insert_many(batch)

        # создаем индексы, если нужно
        for index in legacy_coll.list_indexes():
            index_info = index.to_dict()
            if index_info["name"] != "_id_":
                new_coll.create_index(index_info["key"])
        
        for doc in legacy_coll.find({}):
            doc["_migrated_at"] = "full_load"
        doc["_checksum"] = calculate_checksum(doc)
        batch.append(doc)
        if len(batch) >= 500:
            new_coll.insert_many(batch)
        batch = []
         
                
    print("✅ Full migration complete.")

print("🔍 Проверяем, что создалось в новой базе:")
for name in new_db.list_collection_names():
    count = new_db[name].count_documents({})
    print(f"Коллекция '{name}' — {count} документов")


if __name__ == "__main__":
    full_migrate()
