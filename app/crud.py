import os
from pymongo import MongoClient
from bson.objectid import ObjectId

# Get MongoDB URI from environment variables
MONGO_URI = os.getenv("MONGO_URI")
client = MongoClient(MONGO_URI)

# Connect to the Database
db = client['FlaskApp-Docker']
collection = db['items']

def get_items():
    items = list(collection.find())
    for item in items:
        # Convert ObjectId to string so it can be converted to JSON
        item['_id'] = str(item['_id'])
    return items

def create_item(data):
    result = collection.insert_one(data)
    return str(result.inserted_id)

def delete_item(item_id):
    try:
        result = collection.delete_one({"_id": ObjectId(item_id)})
        return result.deleted_count > 0
    except:
        return False
