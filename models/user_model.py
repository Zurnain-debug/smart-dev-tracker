from db import users_collection
from bson.objectid import ObjectId
from datetime import datetime

class User:
    """User model for MongoDB operations"""

    @staticmethod
    def create(username, email, password):
        """Create a new user"""
        user = {
            'username': username,
            'email': email.lower(),
            'password': password,
            'createdAt': datetime.utcnow(),
            'updatedAt': datetime.utcnow()
        }
        result = users_collection.insert_one(user)
        user['_id'] = result.inserted_id
        return user

    @staticmethod
    def find_by_email(email):
        """Find user by email"""
        return users_collection.find_one({'email': email.lower()})

    @staticmethod
    def find_by_id(user_id):
        """Find user by ID"""
        try:
            return users_collection.find_one({'_id': ObjectId(user_id)})
        except:
            return None

    @staticmethod
    def exists_by_email(email):
        """Check if user exists by email"""
        return users_collection.find_one({'email': email.lower()}) is not None
