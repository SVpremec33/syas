import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

uri = os.getenv("MONGO_URI")
legacy_name = os.getenv("LEGACY_DB")
new_name = os.getenv("NEW_DB")

client = MongoClient(uri)
legacy_db = client[legacy_name]
new_db = client[new_name]

def stream_changes():
    print("🔁 Starting CDC replication...")
    collections = legacy_db.list_collection_names()

    for coll_name in collections:
        coll = legacy_db[coll_name]
        print(f"👂 Watching changes in collection: {coll_name}")

        with coll.watch(full_document="updateLookup") as stream:
            for change in stream:
                op_type = change["operationType"]
                full_doc = change.get("fullDocument")
                doc_id = change["documentKey"]["_id"]

                new_coll = new_db[coll_name]

                if op_type == "insert":
                    new_coll.insert_one(full_doc)
                    print(f"✅ Inserted {doc_id} into {coll_name}")

                elif op_type == "update":
                    new_coll.replace_one({"_id": doc_id}, full_doc, upsert=True)
                    print(f"♻️ Updated {doc_id} in {coll_name}")

                elif op_type == "delete":
                    new_coll.delete_one({"_id": doc_id})
                    print(f"🗑 Deleted {doc_id} from {coll_name}")

if __name__ == "__main__":
    stream_changes()

