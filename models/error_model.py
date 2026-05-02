from db import error_logs_collection
from bson.objectid import ObjectId
from datetime import datetime

class ErrorLog:
    """ErrorLog model for MongoDB operations"""

    @staticmethod
    def create(user_id, title, description, solution):
        """Create a new error log"""
        log = {
            'userId': ObjectId(user_id),
            'title': title,
            'description': description,
            'solution': solution,
            'createdAt': datetime.utcnow(),
            'updatedAt': datetime.utcnow()
        }
        result = error_logs_collection.insert_one(log)
        log['_id'] = result.inserted_id
        return log

    @staticmethod
    def find_by_user(user_id):
        """Find all error logs for a user, sorted by creation date (newest first)"""
        logs = list(error_logs_collection.find({'userId': ObjectId(user_id)}).sort('createdAt', -1))
        return logs

    @staticmethod
    def find_by_id_and_user(log_id, user_id):
        """Find an error log by ID and ensure it belongs to the user"""
        try:
            return error_logs_collection.find_one({
                '_id': ObjectId(log_id),
                'userId': ObjectId(user_id)
            })
        except:
            return None

    @staticmethod
    def delete_by_id_and_user(log_id, user_id):
        """Delete an error log"""
        try:
            result = error_logs_collection.delete_one({
                '_id': ObjectId(log_id),
                'userId': ObjectId(user_id)
            })
            return result.deleted_count > 0
        except:
            return False
