# verify.py
import os, json, hashlib
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))
legacy_db = client[os.getenv("LEGACY_DB")]
new_db = client[os.getenv("NEW_DB")]

def calculate_checksum(doc):
    doc_copy = doc.copy()
    doc_copy.pop("_id", None)
    return hashlib.md5(json.dumps(doc_copy, sort_keys=True, default=str).encode()).hexdigest()

def verify_collections():
    for coll_name in legacy_db.list_collection_names():
        legacy_docs = list(legacy_db[coll_name].find({}))
        new_docs = list(new_db[coll_name].find({}))

        legacy_count = len(legacy_docs)
        new_count = len(new_docs)
        print(f"{coll_name}: legacy={legacy_count}, new={new_count}")

        # Проверка контрольных сумм
        for ld, nd in zip(legacy_docs, new_docs):
            if calculate_checksum(ld) != nd.get("_checksum"):
                print(f"⚠️ Checksum mismatch in {coll_name}, _id={ld['_id']}")

if __name__ == "__main__":
    verify_collections()
