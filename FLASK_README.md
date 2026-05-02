# Smart Dev Tracker – Flask Version

This is the **Python Flask** implementation of the Smart Dev Tracker application. It maintains 100% feature parity with the Node.js/Express version while using Flask, PyMongo, and Flask-JWT-Extended.

## Migration from Node.js to Flask

### Key Conversions:

| Node.js/Express | Python/Flask |
|---|---|
| `Express` routes | `Flask` Blueprints |
| `Mongoose` models | `PyMongo` collection functions |
| `bcrypt` | `werkzeug.security` |
| `jsonwebtoken` | `Flask-JWT-Extended` |
| Express middleware | Flask decorators |

## Project Structure

```
project/
│── app.py                    # Main Flask application
│── config.py               # Configuration settings
│── db.py                   # MongoDB connection
│── requirements.txt        # Python dependencies
│── models/
│     ├── __init__.py
│     ├── user_model.py     # User collection operations
│     ├── task_model.py     # Task collection operations
│     ├── error_model.py    # Error log collection operations
│── routes/
│     ├── __init__.py
│     ├── auth.py           # Authentication endpoints
│     ├── tasks.py          # Task CRUD endpoints
│     ├── errors.py         # Error log endpoints
│     ├── dashboard.py      # Analytics endpoints
│── middleware/
│     ├── __init__.py
│     ├── auth_middleware.py # JWT verification decorator
│── frontend/
│     ├── index.html        # Login/Register page
│     ├── dashboard.html    # Dashboard page
│     ├── style.css         # Styles
│     ├── script.js         # Frontend logic
```

## Installation

### 1. Install Python dependencies:

```bash
pip install -r requirements.txt
```

### 2. Configure environment variables in `.env`:

```env
MONGO_URI=mongodb://localhost:27017/smart_dev_tracker
JWT_SECRET=your-secret-key-change-in-production
PORT=5000
FLASK_ENV=development
```

### 3. Ensure MongoDB is running:

```bash
# If using MongoDB locally
mongod
```

### 4. Run the Flask app:

```bash
python app.py
```

Or use Flask's development server:

```bash
flask run
```

### 5. Open in browser:

```
http://localhost:5000
```

## API Endpoints

All endpoints return JSON responses with appropriate HTTP status codes.

### Authentication

- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login and get JWT token

### Tasks (Protected)

- `GET /api/tasks` - Get all user tasks
- `POST /api/tasks` - Create new task
- `PUT /api/tasks/<id>` - Update task status
- `DELETE /api/tasks/<id>` - Delete task

### Error Logs (Protected)

- `GET /api/errors` - Get all user error logs
- `POST /api/errors` - Create new error log
- `DELETE /api/errors/<id>` - Delete error log

### Dashboard (Protected)

- `GET /api/dashboard` - Get analytics and productivity score

## Database Collections

### users

```javascript
{
  _id: ObjectId,
  username: String,
  email: String (unique),
  password: String (hashed),
  createdAt: DateTime,
  updatedAt: DateTime
}
```

### tasks

```javascript
{
  _id: ObjectId,
  userId: ObjectId,
  title: String,
  description: String,
  deadline: DateTime,
  status: String (pending|completed),
  createdAt: DateTime,
  updatedAt: DateTime
}
```

### error_logs

```javascript
{
  _id: ObjectId,
  userId: ObjectId,
  title: String,
  description: String,
  solution: String,
  createdAt: DateTime,
  updatedAt: DateTime
}
```

## Authentication

All protected routes require a Bearer token in the Authorization header:

```
Authorization: Bearer <jwt_token>
```

Tokens are valid for **12 hours** by default.

## Frontend Integration

The frontend JavaScript (`script.js`) is **100% compatible** with both Node.js and Flask versions because it communicates through the same REST API.

## Features Preserved from Node.js Version

✅ User authentication with JWT  
✅ Password hashing with security  
✅ Full CRUD operations for tasks  
✅ Error logging system  
✅ Productivity dashboard with analytics  
✅ Protected routes with middleware  
✅ Proper error handling and validation  
✅ Clean MVC architecture  
✅ Modular file structure  

## Development

### Running in Debug Mode

```bash
export FLASK_ENV=development
python app.py
```

### Running in Production

```bash
export FLASK_ENV=production
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Troubleshooting

### MongoDB Connection Error

Ensure MongoDB is running and the `MONGO_URI` in `.env` is correct.

### JWT Token Issues

Make sure `JWT_SECRET` is set in `.env` and is the same secret used for encoding/decoding tokens.

### Import Errors

Ensure you're in the project root directory and all dependencies are installed:

```bash
pip install -r requirements.txt
```

## Notes

- The application uses PyMongo for direct MongoDB access instead of an ORM
- ObjectId strings are automatically converted for JSON responses
- DateTime objects are automatically converted to ISO format strings
- All routes follow REST conventions with proper HTTP status codes
