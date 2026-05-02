import os
from datetime import timedelta

class Config:
    """Base configuration"""
    SECRET_KEY = os.getenv('JWT_SECRET') or 'your-secret-key-change-in-production'
    MONGO_URI = os.getenv('MONGO_URI') or 'mongodb://localhost:27017/smart_dev_tracker'
    JWT_SECRET_KEY = os.getenv('JWT_SECRET') or 'your-secret-key-change-in-production'
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=12)
    PROPAGATE_EXCEPTIONS = True
    JSON_SORT_KEYS = False

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
