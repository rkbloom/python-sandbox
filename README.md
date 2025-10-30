# Python Sandbox

A modern Django-based prototype website for user management, item tracking, and REST API demonstration.

## Features

- 🔐 User authentication and authorization
- 👥 Complete user profile management with CRUD operations
- 📦 Item inventory system with image uploads
- 🔍 Advanced search and filtering
- 📊 RESTful API with Django REST Framework
- 🎨 Modern UI with Tailwind CSS
- ⚡ Dynamic updates with HTMX
- 🔒 Security best practices (CSRF, XSS protection)
- 📱 Fully responsive design

## Tech Stack

- **Backend**: Django 5.0+
- **Database**: PostgreSQL
- **API**: Django REST Framework
- **Frontend**: Tailwind CSS, HTMX
- **Forms**: django-crispy-forms with crispy-tailwind

## Installation

### Prerequisites

- Python 3.10+
- PostgreSQL 12+
- pip and virtualenv

### Setup Steps

1. **Clone the repository**
```bash
git clone <repository-url>
cd python_sandbox
```

2. **Create and activate virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
```

Edit `.env` and configure your settings.

5. **Create PostgreSQL database**
```bash
createdb python_sandbox
```

6. **Run migrations**
```bash
export DJANGO_SETTINGS_MODULE=python_sandbox.settings.development
python manage.py makemigrations
python manage.py migrate
```

7. **Create superuser**
```bash
python manage.py createsuperuser
```

8. **Run the development server**
```bash
python manage.py runserver
```

Visit `http://localhost:8000`

## API Endpoints

### Users API
- `GET /api/users/` - List all user profiles
- `POST /api/users/` - Create a new user profile
- `GET /api/users/{id}/` - Get user profile detail
- `PUT /api/users/{id}/` - Update user profile
- `DELETE /api/users/{id}/` - Delete user profile

### Items API
- `GET /api/items/` - List all items
- `POST /api/items/` - Create a new item
- `GET /api/items/{id}/` - Get item detail
- `PUT /api/items/{id}/` - Update item
- `DELETE /api/items/{id}/` - Delete item

## Testing
```bash
python manage.py test
```

## License

MIT License

---

**Built with ❤️ using Django**