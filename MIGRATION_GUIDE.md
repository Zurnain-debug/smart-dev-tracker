# Flask Migration Guide

## Conversion from Node.js/Express to Python/Flask

This document explains the step-by-step conversion of the Smart Dev Tracker application from Node.js to Flask.

---

## 1. Server Setup

### Node.js (Express):
```javascript
const express = require('express');
const dotenv = require('dotenv');
dotenv.config();

const app = express();
app.use(express.json());
app.listen(PORT);
```

### Python (Flask):
```python
from flask import Flask
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)
app.run()
```

---

## 2. Database Connection

### Node.js (Mongoose):
```javascript
const mongoose = require('mongoose');
const conn = await mongoose.connect(MONGO_URI);
```

### Python (PyMongo):
```python
from pymongo import MongoClient
client = MongoClient(MONGO_URI)
db = client['smart_dev_tracker']
```

---

## 3. Models

### Node.js (Mongoose Schema):
```javascript
const userSchema = new mongoose.Schema({
  username: String,
  email: { type: String, unique: true },
  password: String
}, { timestamps: true });

const User = mongoose.model('User', userSchema);
```

### Python (PyMongo Functions):
```python
class User:
    @staticmethod
    def create(username, email, password):
        user = {
            'username': username,
            'email': email.lower(),
            'password': password,
            'createdAt': datetime.utcnow()
        }
        return users_collection.insert_one(user)

    @staticmethod
    def find_by_email(email):
        return users_collection.find_one({'email': email.lower()})
```

**Key Differences:**
- PyMongo uses functions instead of Mongoose methods
- Manual timestamp handling
- Manual index creation

---

## 4. Password Hashing

### Node.js (bcrypt):
```javascript
const hashedPassword = await bcrypt.hash(password, 10);
const passwordMatch = await bcrypt.compare(password, user.password);
```

### Python (werkzeug.security):
```python
from werkzeug.security import generate_password_hash, check_password_hash

hashed_password = generate_password_hash(password)
check_password_hash(user['password'], password)
```

---

## 5. JWT Authentication

### Node.js (jsonwebtoken):
```javascript
const token = jwt.sign({ userId: user._id }, JWT_SECRET, {
  expiresIn: '12h'
});

const decoded = jwt.verify(token, JWT_SECRET);
```

### Python (Flask-JWT-Extended):
```python
from flask_jwt_extended import create_access_token, jwt_required

access_token = create_access_token(identity=str(user['_id']))

@jwt_required()
def protected_route():
    user_id = get_jwt_identity()
```

---

## 6. Middleware/Decorators

### Node.js (Express Middleware):
```javascript
const protect = (req, res, next) => {
  const token = req.headers.authorization.split(' ')[1];
  const decoded = jwt.verify(token, JWT_SECRET);
  req.userId = decoded.userId;
  next();
};

router.post('/tasks', protect, createTask);
```

### Python (Flask Decorators):
```python
from functools import wraps

def token_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        verify_jwt_in_request()
        user_id = get_jwt_identity()
        return f(user_id, *args, **kwargs)
    return decorated_function

@tasks_bp.route('', methods=['POST'])
@token_required
def create_task(user_id):
    pass
```

---

## 7. Route Handlers

### Node.js (Express Controller):
```javascript
const registerUser = async (req, res) => {
  try {
    const { username, email, password } = req.body;
    
    const user = await User.create({
      username, email, password: hashedPassword
    });
    
    res.status(201).json({ message: 'Success', userId: user._id });
  } catch (error) {
    res.status(500).json({ message: 'Error' });
  }
};
```

### Python (Flask Blueprint):
```python
@auth_bp.route('/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        username = data.get('username')
        
        user = User.create(username, email, hashed_password)
        
        return jsonify({
            'message': 'Success',
            'userId': str(user['_id'])
        }), 201
    except Exception as e:
        return jsonify({'message': 'Error'}), 500
```

---

## 8. Blueprints vs Routes

### Node.js (Express Routers):
```javascript
const router = express.Router();

router.post('/register', registerUser);
router.post('/login', loginUser);

module.exports = router;

// In server.js
app.use('/api/auth', authRoutes);
```

### Python (Flask Blueprints):
```python
from flask import Blueprint

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@auth_bp.route('/register', methods=['POST'])
def register(): pass

# In app.py
app.register_blueprint(auth_bp)
```

---

## 9. Data Type Conversions

### ObjectId Handling

**Node.js (Mongoose automatic):**
```javascript
// Returns ObjectId directly
const task = await Task.findById(id);
task._id // ObjectId
```

**Python (Manual conversion):**
```python
from bson.objectid import ObjectId

task = tasks_collection.find_one({'_id': ObjectId(id)})

# Convert to string for JSON
task['_id'] = str(task['_id'])
```

### DateTime Handling

**Node.js (Mongoose automatic):**
```javascript
// timestamps: true creates createdAt/updatedAt automatically
task.createdAt // Date object, auto-serialized to ISO string
```

**Python (Manual conversion):**
```python
from datetime import datetime

# Add timestamps manually
'createdAt': datetime.utcnow()

# Convert to ISO string for JSON response
task['createdAt'] = task['createdAt'].isoformat()
```

---

## 10. Error Handling

### Node.js:
```javascript
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(err.status || 500).json({ message: err.message });
});
```

### Python:
```python
@app.errorhandler(404)
def not_found(error):
    return {'message': 'Resource not found'}, 404

@app.errorhandler(500)
def internal_error(error):
    return {'message': 'Server error'}, 500
```

---

## 11. Static File Serving

### Node.js:
```javascript
app.use(express.static(path.join(__dirname, 'frontend')));

app.get('/', (req, res) => {
  res.sendFile(path.join(__dirname, 'frontend', 'index.html'));
});
```

### Python:
```python
from flask import send_file, send_from_directory

@app.route('/')
def index():
    return send_file('frontend/index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('frontend', path)
```

---

## 12. Query Operations

### Node.js (Mongoose):
```javascript
// Find with filter
const tasks = await Task.find({ userId: req.userId });

// Find and update
const task = await Task.findOneAndUpdate(
  { _id: id, userId: req.userId },
  { status: 'completed' },
  { new: true }
);

// Find and delete
await Task.findOneAndDelete({ _id: id, userId: req.userId });
```

### Python (PyMongo):
```python
from bson.objectid import ObjectId

# Find with filter
tasks = list(tasks_collection.find({'userId': ObjectId(user_id)}))

# Find and update
task = tasks_collection.find_one_and_update(
    {'_id': ObjectId(id), 'userId': ObjectId(user_id)},
    {'$set': {'status': 'completed'}},
    return_document=True
)

# Find and delete
result = tasks_collection.delete_one({
    '_id': ObjectId(id),
    'userId': ObjectId(user_id)
})
deleted = result.deleted_count > 0
```

---

## Summary of Changes

| Aspect | Node.js | Python |
|--------|---------|--------|
| Framework | Express | Flask |
| Database Driver | Mongoose (ODM) | PyMongo (Driver) |
| Password Hashing | bcrypt | werkzeug.security |
| JWT | jsonwebtoken | Flask-JWT-Extended |
| Middlewares | Express middleware | Flask decorators |
| Routes | Express Routers | Flask Blueprints |
| Request/Response | req/res objects | Flask request/jsonify |
| Async/Await | Native JavaScript | Python async/await capable |
| Type Validation | Runtime | Runtime (optional type hints) |

---

## Testing the Conversion

All API endpoints work exactly the same way:

```bash
# Register
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"test","email":"test@example.com","password":"password"}'

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password"}'

# Create Task (requires token)
curl -X POST http://localhost:5000/api/tasks \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"title":"Task","description":"Desc","deadline":"2024-12-31"}'
```

The frontend remains **100% unchanged** because it communicates via the same REST API!
