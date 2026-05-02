# Smart Dev Tracker – Internship Task & Skill Analyzer

A full-stack productivity application available in **two implementations**:
- **Node.js/Express version** (Original)
- **Python/Flask version** (Converted)

Both versions provide identical functionality through the same REST API and share the same frontend.

## Choose Your Version

### Node.js/Express
- **Start:** `npm install && npm run dev`
- **Documentation:** See this README
- **Details:** Express.js, Mongoose, bcrypt, jsonwebtoken

### Python/Flask
- **Start:** `pip install -r requirements.txt && python app.py`
- **Documentation:** See [FLASK_README.md](FLASK_README.md)
- **Migration Guide:** See [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md)
- **Details:** Flask, PyMongo, werkzeug.security, Flask-JWT-Extended

Both versions use the same MongoDB database and are 100% compatible with the same frontend.

## Features

- User registration and login with JWT authentication
- Secure password hashing with bcrypt
- Task CRUD operations for each authenticated user
- Error log tracking with title, description, and solution
- Analytics dashboard with productivity score and performance suggestion
- Protected REST API routes with middleware

## Project Structure

```
project/
│── server.js
│── config/
│     ├── db.js
│── models/
│     ├── User.js
│     ├── Task.js
│     ├── ErrorLog.js
│── routes/
│     ├── authRoutes.js
│     ├── taskRoutes.js
│     ├── errorRoutes.js
│     ├── dashboardRoutes.js
│── middleware/
│     ├── authMiddleware.js
│── controllers/
│     ├── authController.js
│     ├── taskController.js
│     ├── errorController.js
│     ├── dashboardController.js
│── frontend/
│     ├── index.html
│     ├── dashboard.html
│     ├── style.css
│     ├── script.js
│── .env
│── package.json
│── README.md
```

## Installation

1. Install dependencies:

```bash
npm install
```

2. Configure environment variables in `.env`:

```env
MONGO_URI=
JWT_SECRET=
PORT=5000
```

3. Start the server:

```bash
npm run dev
```

4. Open the app in your browser:

```text
http://localhost:5000
```

## API Endpoints

- `POST /api/auth/register`
- `POST /api/auth/login`
- `GET /api/tasks`
- `POST /api/tasks`
- `PUT /api/tasks/:id`
- `DELETE /api/tasks/:id`
- `GET /api/errors`
- `POST /api/errors`
- `DELETE /api/errors/:id`
- `GET /api/dashboard`

## Notes

- All protected routes require a valid JWT token in the `Authorization` header.
- Frontend stores the JWT token in `localStorage`.
- The dashboard page is accessible after login and shows analytics, tasks, and error logs.
