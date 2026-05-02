from flask import Blueprint, request, jsonify
from middleware.auth_middleware import token_required
from models.task_model import Task
from bson.objectid import ObjectId
from datetime import datetime

tasks_bp = Blueprint('tasks', __name__, url_prefix='/api/tasks')

@tasks_bp.route('', methods=['GET'])
@token_required
def get_tasks(user_id):
    """Get all tasks for authenticated user"""
    try:
        tasks = Task.find_by_user(user_id)
        
        # Convert ObjectId to string for JSON serialization
        for task in tasks:
            task['_id'] = str(task['_id'])
            task['userId'] = str(task['userId'])
            # Convert datetime to ISO format string
            if isinstance(task.get('createdAt'), datetime):
                task['createdAt'] = task['createdAt'].isoformat()
            if isinstance(task.get('updatedAt'), datetime):
                task['updatedAt'] = task['updatedAt'].isoformat()
            if isinstance(task.get('deadline'), datetime):
                task['deadline'] = task['deadline'].isoformat()
        
        return jsonify(tasks), 200

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'message': 'Failed to fetch tasks'}), 500


@tasks_bp.route('', methods=['POST'])
@token_required
def create_task(user_id):
    """Create a new task"""
    try:
        data = request.get_json()

        # Validate input
        title = data.get('title', '').strip()
        description = data.get('description', '').strip()
        deadline = data.get('deadline', '').strip()
        status = data.get('status', 'pending')

        if not title or not description or not deadline:
            return jsonify({'message': 'Title, description, and deadline are required'}), 400

        # Create task
        task = Task.create(user_id, title, description, deadline, status)

        # Convert for JSON response
        task['_id'] = str(task['_id'])
        task['userId'] = str(task['userId'])
        if isinstance(task.get('createdAt'), datetime):
            task['createdAt'] = task['createdAt'].isoformat()
        if isinstance(task.get('updatedAt'), datetime):
            task['updatedAt'] = task['updatedAt'].isoformat()
        if isinstance(task.get('deadline'), datetime):
            task['deadline'] = task['deadline'].isoformat()

        return jsonify({
            'message': 'Task created successfully',
            'task': task
        }), 201

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'message': 'Failed to create task'}), 500


@tasks_bp.route('/<task_id>', methods=['PUT'])
@token_required
def update_task(user_id, task_id):
    """Update task status"""
    try:
        data = request.get_json()
        status = data.get('status', '').strip()

        if status not in ['pending', 'completed']:
            return jsonify({'message': 'Status must be pending or completed'}), 400

        # Update task
        task = Task.update_status(task_id, user_id, status)

        if not task:
            return jsonify({'message': 'Task not found'}), 404

        # Convert for JSON response
        task['_id'] = str(task['_id'])
        task['userId'] = str(task['userId'])
        if isinstance(task.get('createdAt'), datetime):
            task['createdAt'] = task['createdAt'].isoformat()
        if isinstance(task.get('updatedAt'), datetime):
            task['updatedAt'] = task['updatedAt'].isoformat()
        if isinstance(task.get('deadline'), datetime):
            task['deadline'] = task['deadline'].isoformat()

        return jsonify({
            'message': 'Task updated successfully',
            'task': task
        }), 200

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'message': 'Failed to update task'}), 500


@tasks_bp.route('/<task_id>', methods=['DELETE'])
@token_required
def delete_task(user_id, task_id):
    """Delete a task"""
    try:
        deleted = Task.delete_by_id_and_user(task_id, user_id)

        if not deleted:
            return jsonify({'message': 'Task not found'}), 404

        return jsonify({'message': 'Task deleted successfully'}), 200

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'message': 'Failed to delete task'}), 500
