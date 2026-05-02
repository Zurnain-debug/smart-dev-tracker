from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from flask import jsonify
from functools import wraps

def token_required(f):
    """Decorator to protect routes with JWT authentication"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        try:
            verify_jwt_in_request()
            user_id = get_jwt_identity()
            return f(user_id, *args, **kwargs)
        except Exception as e:
            return jsonify({'message': 'Authorization token missing or invalid'}), 401
    return decorated_function
