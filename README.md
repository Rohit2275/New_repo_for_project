# Employee Management System

A small application for a local DevOps learning project.

## Components
- Frontend: static HTML, CSS and JavaScript
- Backend: Python FastAPI
- Database: PostgreSQL

## API endpoints
- `GET /` — API welcome message
- `GET /health` — API and database health check
- `GET /employees` — list employees
- `GET /employees/{employee_id}` — get one employee

## Database configuration
The backend reads `DATABASE_URL` from the environment. Its local default is:
`postgresql+psycopg://employee_user:employee_pass@localhost:5432/employee_db`

These are demo-only credentials, not for production use.

## Frontend configuration
The API URL is currently `http://127.0.0.1:8000` in `frontend/app.js`.

## DevOps learning scope
This source bundle intentionally excludes Dockerfile, Docker Compose,
Ansible inventory and playbooks. You will create those during the project.
