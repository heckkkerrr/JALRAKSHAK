# database.py

import motor.motor_asyncio
from bson import ObjectId

# Your new, correct connection string for the India-based server
MONGO_DETAILS = "mongodb+srv://siddharthjaspal_db_user:dbuserjalrakshak@final.u4z3nog.mongodb.net/?retryWrites=true&w=majority&appName=final"


client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_DETAILS)

# Create a database named 'jal_rakshak'
database = client.jal_rakshak

# Create references to your collections (like tables)
user_collection = database.get_collection("users")
water_data_collection = database.get_collection("water_data")

# Helper function to parse MongoDB's _id
def parse_id(data) -> dict:
    data["id"] = str(data["_id"])
    del data["_id"]
    return data