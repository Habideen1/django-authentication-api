# Django Authentication API

A beginner-friendly Django REST Framework project that demonstrates how user authentication works using Token Authentication.

---

## Features

- User Registration
- User Login
- Token Authentication
- User Profile Endpoint
- Protected Routes
- API Testing with Postman

---

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite
- DRF Token Authentication

---

## Project Structure

```text
authentication/
│
├── accounts/
│   ├── views.py
│   ├── urls.py
│   ├── serializers.py
│   └── models.py
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate into project:

```bash
cd authentication
```

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run migrations:

```bash
python manage.py migrate
```

Start server:

```bash
python manage.py runserver
```

---

## API Endpoints

### Register User

```http
POST /api/register/
```

Request:

```json
{
  "username": "john",
  "email": "john@example.com",
  "password": "password123"
}
```

---

### Login User

```http
POST /api/login/
```

Request:

```json
{
  "username": "john",
  "password": "password123"
}
```

Response:

```json
{
  "token": "generated_token"
}
```

---

### User Profile

```http
GET /api/profile/
```

Headers:

```text
Authorization: Token generated_token
```

Response:

```json
{
  "username": "john",
  "email": "john@example.com"
}
```

---

## Authentication Flow

```text
Register
   ↓
Login
   ↓
Receive Token
   ↓
Attach Token to Request
   ↓
Access Protected Endpoints
```

---

## Learning Objectives

This project teaches:

- Django Project Structure
- Django Apps
- URL Routing
- Serializers
- APIViews
- Authentication
- Token Management
- API Testing with Postman

---

## Author

Haybee