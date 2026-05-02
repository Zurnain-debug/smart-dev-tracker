# Quick Start Guide

## 🚀 Choose Your Version

Your Smart Dev Tracker project now has **two fully functional implementations**:

### Option 1: Node.js/Express (Original)
```bash
npm install
npm run dev
```
→ Server runs on http://localhost:5000

### Option 2: Python/Flask (Converted)
```bash
pip install -r requirements.txt
python app.py
```
→ Server runs on http://localhost:5000

---

## Before You Start

Both versions require:

### 1. MongoDB Running
```bash
# Windows
mongod

# macOS
brew services start mongodb-community

# Linux
sudo systemctl start mongod
```

### 2. Environment Configuration
Create a `.env` file in the project root:

```env
MONGO_URI=mongodb://localhost:27017/smart_dev_tracker
JWT_SECRET=your-secret-key-change-in-production
PORT=5000
FLASK_ENV=development  # Only for Flask version
```

---

## Step-by-Step Setup

### Node.js Version

```bash
# 1. Install dependencies
npm install

# 2. Make sure .env is configured
# (MONGO_URI and JWT_SECRET are set)

# 3. Run the server
npm run dev

# 4. Open browser
# http://localhost:5000
```

### Python Version

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Make sure .env is configured
# (MONGO_URI and JWT_SECRET are set)

# 3. Run the server
python app.py

# 4. Open browser
# http://localhost:5000
```

---

## What to Do First

### 1. Register
- Click "Register" tab
- Enter username, email, password
- Click "Submit"

### 2. Login
- Enter email and password
- Click "Submit"
- You'll be redirected to the dashboard

### 3. Create Tasks
- Enter task title, description, deadline
- Click "Add Task"

### 4. Track Errors
- Fill in error title, description, solution
- Click "Log Error"

### 5. Monitor Progress
- View analytics on the dashboard
- Track productivity score
- See performance suggestions

---

## API Testing (cURL)

### Register
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "securepass123"
  }'
```

### Login
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "securepass123"
  }'
```

**Response:**
```json
{
  "token": "eyJhbGciOiJIUzI1NiIs...",
  "username": "john_doe",
  "email": "john@example.com"
}
```

### Create Task (Use the token from login)
```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIs..." \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Fix Authentication Bug",
    "description": "JWT token expiration not working properly",
    "deadline": "2024-12-31"
  }'
```

### Get All Tasks
```bash
curl -X GET http://localhost:5000/api/tasks \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIs..."
```

### Get Dashboard Analytics
```bash
curl -X GET http://localhost:5000/api/dashboard \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIs..."
```

**Response:**
```json
{
  "totalTasks": 5,
  "completedTasks": 3,
  "pendingTasks": 2,
  "productivity": 60,
  "suggestion": "Good progress"
}
```

---

## Troubleshooting

### "MongoDB connection failed"
- [ ] Is MongoDB running? (`mongod` command)
- [ ] Is `MONGO_URI` correct in `.env`?
- [ ] Default: `mongodb://localhost:27017/smart_dev_tracker`

### "Cannot find module" (Node.js)
- [ ] Run `npm install` again
- [ ] Delete `node_modules` and `package-lock.json`, then reinstall

### "No module named 'flask'" (Python)
- [ ] Run `pip install -r requirements.txt`
- [ ] Are you in a virtual environment? (recommended)

### "Invalid token" error
- [ ] Make sure `JWT_SECRET` in `.env` is the same in both register and login requests
- [ ] Token expires after 12 hours - register and login again if needed

### Port 5000 already in use
- [ ] Change `PORT` in `.env` to a different number (e.g., 5001)
- [ ] Or kill the process using port 5000

---

## Comparing Both Versions

Want to run both simultaneously? Use different ports:

### Terminal 1 (Node.js on port 5000)
```bash
npm run dev
```

### Terminal 2 (Python on port 5001)
```bash
PORT=5001 python app.py
```

Then access:
- Node.js: http://localhost:5000
- Python: http://localhost:5001

Both connect to the same MongoDB database!

---

## File Structure Reference

```
Smart Dev Tracker/
├── app.py              # Flask main app
├── config.py           # Flask config
├── db.py               # MongoDB connection
├── server.js           # Express main server
├── package.json        # Node.js dependencies
├── requirements.txt    # Python dependencies
├── .env                # Environment variables
│
├── models/
│   ├── user_model.py        # Flask: User operations
│   ├── task_model.py        # Flask: Task operations
│   ├── error_model.py       # Flask: Error log operations
│   ├── User.js              # Express: User schema
│   ├── Task.js              # Express: Task schema
│   └── ErrorLog.js          # Express: ErrorLog schema
│
├── routes/
│   ├── auth.py              # Flask: Auth endpoints
│   ├── tasks.py             # Flask: Task endpoints
│   ├── errors.py            # Flask: Error endpoints
│   ├── dashboard.py         # Flask: Dashboard endpoint
│   ├── authRoutes.js        # Express: Auth routes
│   ├── taskRoutes.js        # Express: Task routes
│   ├── errorRoutes.js       # Express: Error routes
│   └── dashboardRoutes.js   # Express: Dashboard routes
│
├── middleware/
│   ├── auth_middleware.py   # Flask: JWT decorator
│   └── authMiddleware.js    # Express: JWT middleware
│
├── controllers/             # Express only
│   ├── authController.js
│   ├── taskController.js
│   ├── errorController.js
│   └── dashboardController.js
│
├── frontend/
│   ├── index.html           # Login/Register (shared)
│   ├── dashboard.html       # Dashboard (shared)
│   ├── style.css            # Styles (shared)
│   └── script.js            # Frontend logic (shared)
│
├── README.md                # Overview
├── FLASK_README.md          # Flask-specific docs
├── MIGRATION_GUIDE.md       # Conversion details
├── CONVERSION_SUMMARY.md    # What was converted
└── QUICK_START.md          # This file
```

---

## Next Steps

1. **Choose your version** - Node.js for familiarity or Python for variety
2. **Install dependencies** - `npm install` or `pip install -r requirements.txt`
3. **Configure .env** - Set MONGO_URI and JWT_SECRET
4. **Start MongoDB** - Run `mongod`
5. **Run the server** - `npm run dev` or `python app.py`
6. **Open browser** - Navigate to http://localhost:5000
7. **Register & login** - Create your account
8. **Start tracking** - Create tasks and error logs

---

## Key Differences Between Versions

| Feature | Node.js | Python |
|---------|---------|--------|
| Framework | Express | Flask |
| Database | Mongoose | PyMongo |
| Hashing | bcrypt | werkzeug |
| JWT | jsonwebtoken | Flask-JWT-Extended |
| Startup | `npm run dev` | `python app.py` |
| Dependencies | node_modules | site-packages (pip) |
| Frontend | Same | Same |
| API | Same | Same |
| Database | Same | Same |

---

## Support

For detailed documentation:
- Node.js: See `README.md`
- Python: See `FLASK_README.md`
- Migration details: See `MIGRATION_GUIDE.md`
- What was converted: See `CONVERSION_SUMMARY.md`

Happy tracking! 🚀
