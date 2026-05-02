from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from werkzeug.security import generate_password_hash, check_password_hash
from models.user_model import User

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.get_json()

        # Validate input
        username = data.get('username', '').strip()
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()

        if not username or not email or not password:
            return jsonify({'message': 'All fields are required'}), 400

        # Check if user already exists
        if User.exists_by_email(email):
            return jsonify({'message': 'Email already registered'}), 409

        # Hash password
        hashed_password = generate_password_hash(password)

        # Create user
        user = User.create(username, email, hashed_password)

        return jsonify({
            'message': 'Registration successful',
            'userId': str(user['_id'])
        }), 201

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'message': 'Failed to register user'}), 500


@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user and return JWT token"""
    try:
        data = request.get_json()

        # Validate input
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()

        if not email or not password:
            return jsonify({'message': 'Email and password are required'}), 400

        # Find user by email
        user = User.find_by_email(email)
        if not user:
            return jsonify({'message': 'Invalid credentials'}), 401

        # Verify password
        if not check_password_hash(user['password'], password):
            return jsonify({'message': 'Invalid credentials'}), 401

        # Create JWT token
        access_token = create_access_token(identity=str(user['_id']))

        return jsonify({
            'token': access_token,
            'username': user['username'],
            'email': user['email']
        }), 200

    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'message': 'Failed to login user'}), 500
