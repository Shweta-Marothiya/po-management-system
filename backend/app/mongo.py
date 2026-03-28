from pymongo import MongoClient

# Connect MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["po_db"]
collection = db["ai_logs"]

# Function to insert AI logs
def save_log(product_name, description):
    collection.insert_one({
        "product": product_name,
        "description": description
    })