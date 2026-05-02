from pymongo import MongoClient
from pymongo.errors import ServerSelectionTimeoutError
import os
from datetime import datetime

# Get MongoDB URI from environment or use default
MONGO_URI = os.getenv('MONGO_URI') or 'mongodb://localhost:27017/smart_dev_tracker'

# Create MongoDB client
try:
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    # Test connection
    client.admin.command('ping')
    db = client['smart_dev_tracker']
    print(f"MongoDB connected: {MONGO_URI}")
except ServerSelectionTimeoutError:
    print(f"MongoDB connection failed: {MONGO_URI}")
    print("Make sure MongoDB is running and the URI is correct.")
    db = None

# Collections
users_collection = db['users'] if db is not None else None
tasks_collection = db['tasks'] if db is not None else None
error_logs_collection = db['error_logs'] if db is not None else None

# Create indexes
def create_indexes():
    """Create necessary indexes for better query performance"""
    if db is not None:
        try:
            users_collection.create_index('email', unique=True)
            tasks_collection.create_index('userId')
            error_logs_collection.create_index('userId')
            print("Indexes created successfully")
        except Exception as e:
            print(f"Error creating indexes: {e}")

# Initialize database
create_indexes()
