import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

uri = os.getenv("MONGO_URI")
client = MongoClient(uri)

print("Все базы данных и их коллекции:")
for db_name in client.list_database_names():
    db = client[db_name]
    collections = db.list_collection_names()
    print(f"База: {db_name}, коллекции: {collections}")