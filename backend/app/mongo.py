from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["po_db"]
collection = db["ai_logs"]
