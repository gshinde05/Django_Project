# Company Project API (Django + DRF)

Implements Clients, Projects, and assignment of existing Users.

## Features
- Register, list, update, delete Clients
- Create Projects for a Client and assign already registered Users
- List Projects assigned to the logged-in User
- Uses PostgreSQL/MySQL (NO SQLite)

## Endpoints
- `GET /api/clients/` — List clients
- `POST /api/clients/` — Create client
- `GET /api/clients/<id>/` — Retrieve client (with nested projects)
- `PATCH/PUT /api/clients/<id>/` — Update client
- `DELETE /api/clients/<id>/` — Delete client
- `POST /api/clients/<client_id>/projects/` — Create project + assign users (ids)
- `GET /api/projects/` — List projects assigned to logged-in user

## Request/Response shape (examples)
**Create Client:**
```json
POST /api/clients/
{ "client_name": "company A" }
```

**Create Project for Client ID:**
```json
POST /api/clients/1/projects/
{
  "project_name": "Project A",
  "users": [1, 2]
}
```

## Setup

1. Create and activate a virtualenv
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Set database environment variables (PostgreSQL example):
   ```bash
   export DB_ENGINE=django.db.backends.postgresql
   export DB_NAME=company_db
   export DB_USER=company_user
   export DB_PASSWORD=company_pass
   export DB_HOST=localhost
   export DB_PORT=5432
   ```
   *(MySQL -> set `DB_ENGINE=django.db.backends.mysql` and `DB_PORT=3306`)*
4. Run migrations and create a superuser:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```
5. Start server:
   ```bash
   python manage.py runserver
   ```

## Notes
- Use Django Admin to create/register Users (`/admin/`).
- All endpoints require authentication (Basic or Session).
