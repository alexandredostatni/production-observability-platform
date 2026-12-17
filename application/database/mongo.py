import os
from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")
MONGODB_DATABASE = os.getenv("MONGODB_DATABASE")

if not MONGODB_URI:
    raise RuntimeError("MONGODB_URI environment variable is not configured.")

client = MongoClient(MONGODB_URI)

database = client[MONGODB_DATABASE]

orders_collection = database["orders"]

def check_connection() -> bool:
    """
    Checks MongoDB connectivity.

    Returns:
        bool: True if the database is reachable.
    """
    try:
        client.admin.command("ping")
        return True
    except Exception:
        return False