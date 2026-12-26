# Launchpad Jobs

A small Django job board for junior developer roles. Visitors can browse listings and submit an application. A logged-in poster can create, edit, and delete jobs and see who applied.

Applications are saved in the database. The project does not send email.

---

## Features

- Public job list with type and tag filters
- Job detail page
- Application form (name, email, note)
- Custom site login (not the admin UI)
- Poster dashboard with application counts
- Owner-only edit and delete

---

## Stack

- Django
- SQLite for local development
- Project-level templates and static files
- Vanilla CSS and a tiny menu script

---

## Apps

| App | Role |
| --- | --- |
| `jobs` | Job and Application models, public pages, CRUD |
| `accounts` | Login, logout, dashboard |
| `config` | Settings and root URLs |

---

## Setup

python -m venv .venv
source .venv/bin/activate
pip install django
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver