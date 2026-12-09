# blog-platform-django

![Views](https://hits.sh/github.com/RasimAghayev/blog-platform-django.svg?label=views&color=092e20)

A Django REST API blog platform with posts, comments, and user authentication.

## Overview

This project provides a RESTful API for a blog platform built with Django and Django REST Framework. It includes functionality for managing blog posts, categories, comments, and user authentication.

## Stack

- Python 3.11+
- Django 4.2+
- Django REST Framework 3.14+
- SQLite (development) / PostgreSQL (production)
- pytest for testing

## Project Structure

```
blog-platform-django/
├── blog/                 # Django project settings
│   ├── settings.py       # Configuration
│   ├── urls.py           # URL routing
│   └── wsgi.py           # WSGI entry point
├── manage.py             # Django management script
├── requirements.txt      # Python dependencies
├── .github/
│   ├── workflows/        # GitHub Actions CI/CD
│   ├── ISSUE_TEMPLATE/   # Issue templates
│   └── dependabot.yml    # Dependabot configuration
├── .gitlab-ci.yml        # GitLab CI configuration
└── README.md             # This file
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/posts/ | List all posts |
| POST | /api/posts/ | Create a post |
| GET | /api/posts/{id}/ | Retrieve a post |
| PUT | /api/posts/{id}/ | Update a post |
| DELETE | /api/posts/{id}/ | Delete a post |
| GET | /api/categories/ | List categories |
| GET | /api/comments/ | List comments |

## Getting Started

### Prerequisites

- Python 3.11+
- pip
- Virtual environment (recommended)

### Installation

```bash
# Clone the repository
git clone https://github.com/RasimAghayev/blog-platform-django.git
cd blog-platform-django

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Start development server
python manage.py runserver
```

### Running Tests

```bash
pytest
```

## Configuration

Environment variables can be set in a `.env` file:

```env
DEBUG=True
SECRET_KEY=your-secret-key
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## License

This project is licensed under the MIT License - see [LICENSE](LICENSE) for details.

## Support

See [SUPPORT.md](SUPPORT.md) for support options and resources.

## Security

See [SECURITY.md](SECURITY.md) for our security policy and vulnerability reporting process.