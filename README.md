# Convo

**Convo** is a Django-based social media web application developed as part of the CodeAlpha Full Stack Development Internship.

## Features

- User registration, login, and logout
- User profiles and profile editing
- Create, edit, and delete posts
- Comment on posts and delete comments
- Like and unlike posts
- Follow and unfollow users
- Paginated post feed
- Django admin integration
- Responsive interface for desktop, tablet, and mobile

## Technology Stack

- **Backend:** Python, Django
- **Frontend:** HTML, CSS, JavaScript, Django Templates
- **Database:** SQLite
- **Environment management:** Python virtual environment
- **Configuration:** python-dotenv
- **Version control:** Git and GitHub

## Requirements

- Python 3.14 or compatible version
- pip
- Git

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Avinash0124/Convo.git
cd Convo
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DJANGO_SECRET_KEY=your-generated-secret-key
```

Generate a secure secret key using:

```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

Copy the generated value into `.env`. Never commit this file to GitHub.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account (optional)

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Running Tests

Run the automated test suite:

```bash
python manage.py test
```

Run Django's system checks:

```bash
python manage.py check
```

## Project Structure

```text
Convo/
├── Convo/              # Django project configuration
├── accounts/           # Authentication and user profiles
├── posts/              # Posts, comments, and feed
├── social/             # Likes and follow relationships
├── templates/          # Shared HTML templates
├── static/
│   ├── css/            # Stylesheets
│   └── js/             # JavaScript
├── .env                # Private environment configuration
├── .gitignore
├── manage.py
└── requirements.txt
```

## Security Notes

- Secret keys are loaded from environment variables.
- Private environment files are excluded from version control.
- POST forms use CSRF protection.
- Authentication and ownership checks protect restricted operations.

## Author

**Avinash**

GitHub: [Avinash0124](https://github.com/Avinash0124)