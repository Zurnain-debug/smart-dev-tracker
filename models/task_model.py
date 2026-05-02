from db import tasks_collection
from bson.objectid import ObjectId
from datetime import datetime

class Task:
    """Task model for MongoDB operations"""

    @staticmethod
    def create(user_id, title, description, deadline, status='pending'):
        """Create a new task"""
        task = {
            'userId': ObjectId(user_id),
            'title': title,
            'description': description,
            'deadline': deadline if isinstance(deadline, datetime) else datetime.fromisoformat(deadline),
            'status': status if status in ['pending', 'completed'] else 'pending',
            'createdAt': datetime.utcnow(),
            'updatedAt': datetime.utcnow()
        }
        result = tasks_collection.insert_one(task)
        task['_id'] = result.inserted_id
        return task

    @staticmethod
    def find_by_user(user_id):
        """Find all tasks for a user, sorted by creation date (newest first)"""
        tasks = list(tasks_collection.find({'userId': ObjectId(user_id)}).sort('createdAt', -1))
        return tasks

    @staticmethod
    def find_by_id_and_user(task_id, user_id):
        """Find a task by ID and ensure it belongs to the user"""
        try:
            return tasks_collection.find_one({
                '_id': ObjectId(task_id),
                'userId': ObjectId(user_id)
            })
        except:
            return None

    @staticmethod
    def update_status(task_id, user_id, status):
        """Update task status"""
        try:
            result = tasks_collection.find_one_and_update(
                {
                    '_id': ObjectId(task_id),
                    'userId': ObjectId(user_id)
                },
                {
                    '$set': {
                        'status': status,
                        'updatedAt': datetime.utcnow()
                    }
                },
                return_document=True
            )
            return result
        except:
            return None

    @staticmethod
    def delete_by_id_and_user(task_id, user_id):
        """Delete a task"""
        try:
            result = tasks_collection.delete_one({
                '_id': ObjectId(task_id),
                'userId': ObjectId(user_id)
            })
            return result.deleted_count > 0
        except:
            return False
