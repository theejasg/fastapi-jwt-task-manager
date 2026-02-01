# FastAPI JWT Task Manager API

A secure, JWT-authenticated Task Manager REST API built with FastAPI, PostgreSQL, SQLAlchemy, Alembic migrations, and Pytest.

This backend service allows users to register, log in with OAuth2, and manage their own tasks — all protected with JWT authentication.

---

## 🛠 Features

- ✅ User registration & login (email + password)
- ✅ JWT authentication with FastAPI OAuth2
- ✅ Password hashing using bcrypt_sha256
- ✅ Per-user task ownership and authorization
- ✅ Task CRUD: Create, Read, Update, Delete
- ✅ PostgreSQL database with SQLAlchemy ORM
- ✅ Alembic database migrations
- ✅ Swagger UI for interactive API testing
- ✅ Automated tests with Pytest

---

## 🧱 Tech Stack

| Component | Technology |
|-----------|------------|
| Web framework | FastAPI |
| Authentication | OAuth2 + JWT |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Testing | Pytest |
| API Docs | Swagger (OpenAPI UI) |

---

## 🚀 Getting Started

### 1. Clone the repo


git clone https://github.com/theejasg/fastapi-jwt-task-manager.git
cd fastapi-jwt-task-manager
