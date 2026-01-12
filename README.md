# 🔐 FastAPI Authentication System

A production-style authentication and user management system built using **FastAPI** and **MySQL**, implementing secure signup, login, JWT-based authentication, and password reset flows. The project follows **clean architecture principles** with clear separation between routing, business logic, security, and data layers.

This repository is designed as a **portfolio-quality backend project** that reflects real-world engineering practices rather than a toy demo.

---

## 🚀 Features Implemented

### ✅ Authentication

#### 1. User Signup (`POST /signup`)

* Creates a new user account
* Prevents duplicate email registration
* Hashes passwords securely before storage
* Stores first name and last name

#### 2. User Login (`POST /login`)

* Verifies email and password
* Issues a **JWT access token** on successful authentication
* Uses short-lived access tokens (no refresh token yet)

#### 3. JWT Security

* JWTs include:

  * `sub` (user email)
  * `exp` (expiry time)
* Token verification is enforced on all protected routes
* Authentication is stateless and request-based

#### 4. Get Current User (`GET /me`) 🔒

* Protected endpoint
* Requires `Authorization: Bearer <access_token>` header
* Returns the authenticated user’s profile information

---

### 🔑 Password Reset Flow

#### 5. Forgot Password (`POST /forgot-password`)

* Generates a secure password reset token
* Hashes the token before storing it in the database
* Stores token expiry and usage status
* **Current behavior:** returns the reset token in the response (email delivery planned)

#### 6. Reset Password (`POST /reset-password`)

* Validates the reset token
* Ensures the token has not expired or been used
* Updates the user’s password securely
* Marks the reset token as used

---

## 🏗 Architecture Overview

The project follows a **clean, layered backend architecture** commonly used in real-world FastAPI applications. Each layer has a single responsibility, making the system easy to understand, test, and extend.

```
app/
├── api/
│   ├── deps.py                 # Request-level dependencies (auth, DB session)
│   └── routes/
│       ├── auth.py             # Authentication & password reset endpoints
│       └── users.py            # User-related protected endpoints
│
├── core/
│   ├── config.py               # Environment & application configuration
│   └── security.py             # Password hashing & JWT utilities
│
├── db/
│   ├── base.py                 # SQLAlchemy Base metadata
│   ├── database.py             # DB engine & session management
│   └── migrations/
│       └── README.md           # Placeholder for Alembic migrations (planned)
│
├── models/
│   ├── user.py                 # User ORM model
│   └── password_reset.py       # Password reset token ORM model
│
├── schemas/
│   ├── user.py                 # User request/response schemas
│   └── password_reset.py       # Password reset schemas
│
├── services/
│   ├── auth_service.py         # Auth & password reset business logic
│   └── user_service.py         # User-related business logic
│
└── main.py                     # FastAPI application entrypoint
```

### Architecture Principles

* **Routes (`api/routes`)**

  * Handle HTTP requests and responses only
  * No business logic

* **Dependencies (`api/deps.py`)**

  * Enforce authentication
  * Inject database sessions

* **Services (`services`)**

  * Contain all business rules
  * Perform database operations

* **Models (`models`)**

  * Define database schema using SQLAlchemy ORM

* **Schemas (`schemas`)**

  * Define request and response validation using Pydantic

* **Core (`core`)**

  * Centralized security logic (JWT, hashing)
  * Centralized configuration loading

* **DB (`db`)**

  * Database connection and session lifecycle management
  * Migration support planned via Alembic

This structure ensures strict separation of concerns and mirrors how backend services are organized in production systems.

---

## ⚙️ Environment Configuration

Environment variables are managed using a `.env` file at the **project root**.

### `.env.example`

```env
# Database
DATABASE_URL=mysql+pymysql://root:PASSWORD@localhost:3306/fastapi_auth

# JWT
SECRET_KEY=super_secret_key_change_me
ALGORITHM=your_algo_used_here
ACCESS_TOKEN_EXPIRE_MINUTES= ""

# Password reset
RESET_TOKEN_EXPIRE_MINUTES=""
```

* `.env` is **never committed**
* `.env.example` documents required configuration

---

## ▶️ Running the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/your-username/your-repo.git
cd your-repo
```

### 2. Create and activate virtual environment

```bash
python -m venv venv
source venv/bin/activate  # Linux / macOS
venv\Scripts\Activate     # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
# update values in .env
```

### 5. Run the server

```bash
uvicorn app.main:app --reload
```

### 6. Access API documentation

* Swagger UI: `http://127.0.0.1:8000/docs`
* ReDoc: `http://127.0.0.1:8000/redoc`

---

## 🧪 Testing

Basic API tests are included to validate authentication flows and protected endpoints.

```bash
pytest
```

---

## ❌ Known Limitations (Intentional)

The following features are **not yet implemented** and are intentionally left for future iterations:

* Refresh tokens
* Logout endpoint (token revocation)
* Email delivery for password reset
* Database migrations using Alembic

These were excluded to keep the initial version focused and explainable.

---

## 🔮 Planned Improvements

* 🔁 Refresh token implementation with rotation and revocation
* 🚪 Logout via refresh token invalidation
* 📧 Email delivery for password reset using SMTP
* 🗄 Database migrations using Alembic
* 🔒 Rate limiting and brute-force protection

---

## 🎯 Why This Project Matters

This project demonstrates:

* Practical understanding of authentication systems
* Secure password handling and JWT usage
* Clean backend architecture used in real teams
* Ability to design extensible systems

It is designed to be **interview-discussable**, not just runnable.

---

## 🧠 Interview Talking Points

* Why JWTs are stateless
* Why logout requires refresh tokens
* Password hashing vs encryption
* Token expiry and security trade-offs
* Separation of concerns in backend systems

---

## 📄 License

This project is intended for learning and portfolio demonstration purposes.
