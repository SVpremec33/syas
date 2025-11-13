# rollback.py
import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))
legacy_db = client[os.getenv("LEGACY_DB")]
new_db = client[os.getenv("NEW_DB")]

def rollback():
    for coll_name in legacy_db.list_collection_names():
        new_db[coll_name].drop()
        for doc in legacy_db[coll_name].find({}):
            new_db[coll_name].insert_one(doc)
        print(f"♻️ Rolled back collection: {coll_name}")
    print("✅ Rollback complete.")

if __name__ == "__main__":
    rollback()
