from flask import Flask, send_file, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
import os
from pathlib import Path

# Load environment variables
load_dotenv()

# Import blueprints
from routes.auth import auth_bp
from routes.tasks import tasks_bp
from routes.errors import errors_bp
from routes.dashboard import dashboard_bp
from config import config

# Get environment
env = os.getenv('FLASK_ENV', 'development')
app_config = config.get(env, config['development'])

# Create Flask app
app = Flask(__name__, static_folder='frontend', static_url_path='')
app.config.from_object(app_config)

# Initialize CORS
CORS(app)

# Initialize JWT
jwt = JWTManager(app)

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(tasks_bp)
app.register_blueprint(errors_bp)
app.register_blueprint(dashboard_bp)

# Serve frontend static files
@app.route('/')
def index():
    """Serve index.html for login/register page"""
    return send_file('frontend/index.html')

@app.route('/dashboard.html')
def dashboard():
    """Serve dashboard.html"""
    return send_file('frontend/dashboard.html')

@app.route('/<path:path>')
def static_files(path):
    """Serve static files (CSS, JS, etc.)"""
    return send_from_directory('frontend', path)

# Error handler
@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return {'message': 'Resource not found'}, 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return {'message': 'Server error'}, 500

if __name__ == '__main__':
    PORT = int(os.getenv('PORT', 5000))
    DEBUG = os.getenv('FLASK_ENV', 'development') == 'development'
    app.run(host='0.0.0.0', port=PORT, debug=DEBUG)
