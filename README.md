# TodoApp: FastAPI task manager

[![tests](https://github.com/Matekotw/fastAPI-Python/actions/workflows/tests.yml/badge.svg)](https://github.com/Matekotw/fastAPI-Python/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)

A multi-user to-do application: a REST API built with FastAPI and a server-rendered UI (Jinja2 + Bootstrap)
on top of it. Users sign in with JWT, see only their own tasks, and an admin can manage all of them.

<p align="center">
  <img src="docs/screenshots/todo-lista.png" width="720" alt="Task list" />
</p>

## Features

- **Authentication**: registration, login with OAuth2 password flow, JWT access tokens (20 min), BCrypt password hashes
- **Tasks**: create, list, edit, complete and delete; every query is filtered by the owner, so users cannot reach each other's tasks
- **Roles**: `admin` endpoints list and delete tasks of all users
- **User account**: profile, password change (old password required), phone number
- **Validation** with Pydantic (title length, priority 1–5)
- **Database migrations** with Alembic, SQLite by default, any SQLAlchemy URL via `DATABASE_URL`
- **Tests** with pytest and FastAPI `TestClient` on a separate test database
- **API docs**: Swagger UI at `/docs`

## Tech stack

Python 3.12 · FastAPI · SQLAlchemy 2 · Alembic · Pydantic 2 · python-jose (JWT) · passlib/BCrypt · Jinja2 · Bootstrap · pytest · GitHub Actions

## Project structure

```
TodoApp/
├── main.py            app, static files, routers
├── database.py        engine and session (DATABASE_URL)
├── models.py          Users, Todos
├── routers/
│   ├── auth.py        registration, login, JWT
│   ├── todos.py       task CRUD + pages
│   ├── admin.py       admin-only endpoints
│   └── users.py       account endpoints
├── alembic/           migrations
├── templates/         Jinja2 pages
├── static/            CSS / JS
└── test/              pytest tests
```

## Running locally

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env               # then set SECRET_KEY, e.g.:
python -c "import secrets; print(secrets.token_hex(32))"

uvicorn TodoApp.main:app --reload
```

- UI: http://127.0.0.1:8000 (redirects to the task list, log in or register first)
- Swagger UI: http://127.0.0.1:8000/docs

Run the tests from the repository root:

```bash
SECRET_KEY=test pytest TodoApp/test
```

## API

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/auth/` | register a user |
| `POST` | `/auth/token` | log in, returns a JWT |
| `GET` | `/todos/` | current user's tasks |
| `GET` | `/todos/todo/{id}` | one task |
| `POST` | `/todos/todo` | create a task |
| `PUT` | `/todos/todo/{id}` | update a task |
| `DELETE` | `/todos/todo/{id}` | delete a task |
| `GET` | `/user/` | current user's profile |
| `PUT` | `/user/password` | change password |
| `GET` | `/admin/todo` | all tasks (admin) |
| `DELETE` | `/admin/todo/{id}` | delete any task (admin) |
| `GET` | `/healthy` | health check |

## Screenshots

<p>
  <img src="docs/screenshots/panel-logowania.png" width="49%" alt="Login page" />
  <img src="docs/screenshots/todo-kreator.png" width="49%" alt="New task form" />
  <img src="docs/screenshots/funkcja-edytowania.png" width="49%" alt="Editing a task" />
  <img src="docs/screenshots/swager-doc.png" width="49%" alt="Swagger UI" />
</p>

## Known limitations

- The role is chosen in the registration form. In a real deployment registration would always create a
  regular user and only an admin would grant the `admin` role.
- The JWT is kept in a cookie readable by JavaScript; an `HttpOnly` cookie would be safer.

## License

[MIT](LICENSE)
