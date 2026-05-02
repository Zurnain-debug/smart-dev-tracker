from flask import Blueprint, request, jsonify
from middleware.auth_middleware import token_required
from models.error_model import ErrorLog
from datetime import datetime

errors_bp = Blueprint('errors', __name__, url_prefix='/api/errors')

@errors_bp.route('', methods=['GET'])
@token_required
def get_error_logs(user_id):
    """Get all error logs for authenticated user"""
    try:
        logs = ErrorLog.find_by_user(user_id)

        # Convert ObjectId to string for JSON serialization
        for log in logs:
            log['_id'] = str(log['_id'])
            log['userId'] = str(log['userId'])
            # Convert datetime to ISO format string
            if isinstance(log.get('createdAt'), datetime):
                log['createdAt'] = log['createdAt'].isoformat()
            if isinstance(log.get('updatedAt'), datetime):
                log['updatedAt'] = log['updatedAt'].isoformat()

        return jsonify(logs), 200

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'message': 'Failed to fetch error logs'}), 500


@errors_bp.route('', methods=['POST'])
@token_required
def create_error_log(user_id):
    """Create a new error log"""
    try:
        data = request.get_json()

        # Validate input
        title = data.get('title', '').strip()
        description = data.get('description', '').strip()
        solution = data.get('solution', '').strip()

        if not title or not description or not solution:
            return jsonify({'message': 'Title, description, and solution are required'}), 400

        # Create error log
        log = ErrorLog.create(user_id, title, description, solution)

        # Convert for JSON response
        log['_id'] = str(log['_id'])
        log['userId'] = str(log['userId'])
        if isinstance(log.get('createdAt'), datetime):
            log['createdAt'] = log['createdAt'].isoformat()
        if isinstance(log.get('updatedAt'), datetime):
            log['updatedAt'] = log['updatedAt'].isoformat()

        return jsonify({
            'message': 'Error log created successfully',
            'log': log
        }), 201

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'message': 'Failed to create error log'}), 500


@errors_bp.route('/<log_id>', methods=['DELETE'])
@token_required
def delete_error_log(user_id, log_id):
    """Delete an error log"""
    try:
        deleted = ErrorLog.delete_by_id_and_user(log_id, user_id)

        if not deleted:
            return jsonify({'message': 'Error log not found'}), 404

        return jsonify({'message': 'Error log deleted successfully'}), 200

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'message': 'Failed to delete error log'}), 500
