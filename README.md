# Zentrix (Django) — Learn. Build. Innovate.

A technology learning platform. Python + Django backend, SQLite database (MySQL ready),
HTML/CSS templates, a little JavaScript for polish.

## Run it

```bash
# 1. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install Django
pip install -r requirements.txt

# 3. Create the database tables from models.py
python manage.py makemigrations courses
python manage.py migrate

# 4. Load the 9 starter courses
python manage.py seed_courses

# 5. Create an admin login
python manage.py createsuperuser

# 6. Start the server
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the site and http://127.0.0.1:8000/admin/ for the admin panel.

## Project map

```
zentrix_django/
├── manage.py                 Command-line tool
├── config/                   Project settings
│   ├── settings.py           Apps, database, templates, static files
│   └── urls.py               Top-level URLs (/admin/ + the courses app)
├── courses/                  The app
│   ├── models.py             Tables: Category, Course, Outcome, SyllabusItem, ContactMessage
│   ├── views.py              Page logic (home, course_list, course_detail, about, contact)
│   ├── urls.py               URL -> view routing
│   ├── forms.py              Contact form + validation
│   ├── admin.py              Admin panel setup
│   ├── data/courses.json     Starter course data
│   └── management/commands/seed_courses.py   Loads courses.json into the DB
├── templates/                HTML (base.html is shared by every page)
└── static/                   css/style.css, js/main.js
```

## How a request flows

`Browser → config/urls.py → courses/urls.py → views.py → models.py (SQL) → template → HTML back to browser`

## Things to try (good practice, one commit each)

1. Add a new course in the admin panel and watch it appear on the site.
2. Add a `Path` model so learning paths live in the database instead of `PATHS` in views.py.
3. Add pagination to the course list.
4. Switch the database to MySQL (see the commented block in `config/settings.py`).
5. Write tests in `courses/tests.py` for the course filters.
6. Add user sign up / login with `django.contrib.auth` (Phase 2).

## Before deploying

Set `DJANGO_SECRET_KEY` and `DJANGO_DEBUG=0` as environment variables, and add your domain to
`DJANGO_ALLOWED_HOSTS`. GitHub Pages can't run Django; use a host like Render, Railway or PythonAnywhere.
