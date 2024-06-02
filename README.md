# 🔐 Django Auth API

A production-ready authentication system built with **Django REST Framework** and **JWT**. Features custom user model, role-based permissions, token blacklisting on logout, and a full test suite.

## 🚀 Tech Stack

- **Django 5** — Batteries-included web framework
- **Django REST Framework** — Powerful API toolkit
- **SimpleJWT** — JWT access & refresh tokens with blacklist support
- **django-cors-headers** — CORS configuration
- **Pytest + pytest-django** — Automated testing

## 📁 Project Structure

```
django-auth-api/
├── core/
│   ├── settings.py      # Project configuration
│   ├── urls.py          # Root URL routing
│   └── wsgi.py
├── users/
│   ├── models.py        # Custom User model with roles
│   ├── serializers.py   # Register, Profile, ChangePassword
│   ├── views.py         # All auth views
│   ├── urls.py          # Auth URL patterns
│   ├── permissions.py   # Role-based custom permissions
│   ├── admin.py         # Django admin config
│   └── tests.py         # Pytest test suite
├── manage.py
├── Dockerfile
├── pytest.ini
└── requirements.txt
```

## ⚙️ Installation & Setup

```bash
# Clone the repo
git clone https://github.com/your-username/django-auth-api.git
cd django-auth-api

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# (Optional) Create superuser for admin panel
python manage.py createsuperuser

# Start the server
python manage.py runserver
```

API available at `http://localhost:8000`

### Docker

```bash
docker build -t django-auth-api .
docker run -p 8000:8000 django-auth-api
```

## 📖 API Endpoints

| Method | Endpoint                        | Description                        | Auth Required |
|--------|---------------------------------|------------------------------------|---------------|
| POST   | /api/auth/register/             | Register new user + get tokens     | No            |
| POST   | /api/auth/login/                | Login with email & password        | No            |
| POST   | /api/auth/logout/               | Blacklist refresh token            | ✅ Yes         |
| POST   | /api/auth/token/refresh/        | Get new access token               | No            |
| GET    | /api/auth/profile/              | View own profile                   | ✅ Yes         |
| PATCH  | /api/auth/profile/              | Update own profile                 | ✅ Yes         |
| PUT    | /api/auth/change-password/      | Change password                    | ✅ Yes         |
| GET    | /api/auth/users/                | List all users (Admin only)        | ✅ Admin       |
| GET    | /api/auth/users/\<id\>/         | Get user detail (Admin or owner)   | ✅ Yes         |

## 🔑 Auth Flow

```bash
# 1. Register
POST /api/auth/register/
{
  "email": "user@example.com",
  "username": "johndoe",
  "password": "StrongPass123!",
  "password2": "StrongPass123!"
}
# → Returns user data + access & refresh tokens

# 2. Login
POST /api/auth/login/
{ "email": "user@example.com", "password": "StrongPass123!" }
# → Returns access + refresh tokens

# 3. Authenticated request
GET /api/auth/profile/
Authorization: Bearer <access_token>

# 4. Refresh access token
POST /api/auth/token/refresh/
{ "refresh": "<refresh_token>" }

# 5. Logout (blacklists the token)
POST /api/auth/logout/
{ "refresh": "<refresh_token>" }
```

## 👥 Roles & Permissions

| Role     | List Users | Manage Others |
|----------|------------|---------------|
| `viewer` | ❌          | ❌             |
| `editor` | ❌          | ❌             |
| `admin`  | ✅          | ✅             |

## 🧪 Running Tests

```bash
pytest users/tests.py -v
```

## 🌟 Features

- ✅ Custom User model (email as USERNAME_FIELD)
- ✅ JWT access & refresh tokens (SimpleJWT)
- ✅ Token blacklisting on logout
- ✅ Automatic token rotation on refresh
- ✅ Role-based permissions (admin / editor / viewer)
- ✅ Password validation (Django built-in validators)
- ✅ Django Admin panel configured
- ✅ CORS headers support
- ✅ Full Pytest test suite
- ✅ Docker ready

## 📄 License

MIT
