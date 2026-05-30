# Python SQL DB Template

A reusable Python database foundation inspired by Laravel-style data management, built with **SQLAlchemy 2.0**, **Alembic**, and **Pydantic v2**.

This repository is meant to serve as a clean starting point for Python projects that need a standard SQL database layer with:
- ORM models
- migrations
- repositories
- services
- data schemas
- reusable patterns for common SQL databases

## Features

- SQLAlchemy 2.0 ORM models
- Alembic migrations
- Repository pattern
- Service layer
- Pydantic schemas for input/output validation
- Common model mixins like timestamps
- Ready for PostgreSQL, MySQL, MariaDB, SQLite, and other SQL databases
- Clean structure inspired by Laravel's data layer style

## Tech Stack

- Python 3.12+
- SQLAlchemy 2.0
- Alembic
- Pydantic v2
- python-dotenv
- psycopg (for PostgreSQL)

## Project Structure

```text
python-sql-db-template/
├── alembic/
│   ├── versions/
│   └── env.py
│
├── app/
│   ├── core/
│   │   ├── config.py
│   │   └── database.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── user.py
│   │   └── role.py
│   │
│   ├── repositories/
│   │   ├── base.py
│   │   └── user.py
│   │
│   ├── schemas/
│   │   ├── user.py
│   │   └── role.py
│   │
│   └── services/
│       ├── role.py
│
├── tests/
├── .env.example
├── .gitignore
├── alembic.ini
├── pyproject.toml
├── README.md
└── main.py
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/python-sql-db-template.git
cd python-sql-db-template
```
### 2. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

Using pip:

```bash
pip install -e .
```

Or using uv:

```bash
uv sync
```

## Configuration

Create a `.env` file at the root of the project.

Example:

```.env
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/app
```

You can copy from .env.example:

```bash
cp .env.example .env
```

## Database Setup

### Create and run migrations

Initialize Alembic if needed:

```bash
alembic init alembic
```

Generate a migration:

```bash
alembic revision --autogenerate -m "initial migration"
```

Apply migrations:

```bash
alembic upgrade head
```

Rollback the last migration:

```bash
alembic downgrade -1
```

## Core Concepts

### Models

ORM models represent database tables.

Example:

```python
class User(Base, TimestampMixin):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
```

### Repositories

Repositories handle database queries and persistence logic.

Example:

```python
user = user_repository.find(1)
users = user_repository.all()
user = user_repository.first(email="test@example.com")
```

### Services

Services contain business logic and coordinate repositories.

Example:

```python
created_user = user_service.create_user(payload)
```

### Schemas

Pydantic schemas validate input and shape output.

Example:

```python
class UserCreate(BaseModel):
    email: EmailStr
    full_name: str | None = None
    password: str
```

## Example Flow

### Create a user
1. Receive a UserCreate payload
2. Hash the password in the service layer
3. Build a User ORM object
4. Save it through the repository
5. Return a UserRead schema

## Naming Convention

This template uses a clean convention:

- ORM models: User, Role
- Input schemas: UserCreate, UserUpdate
- Output schemas: UserRead
- Repositories: UserRepository
- Services: UserService

Avoid suffixing ORM models with Model unless you really need to distinguish them from other classes.

## Recommended Patterns

### Use `Mapped[...]` and `mapped_column(...)`

Prefer SQLAlchemy 2.0 style:

```python
id: Mapped[int] = mapped_column(primary_key=True)
```

### Use ConfigDict(from_attributes=True) in read schemas

This lets Pydantic read from ORM objects:

```python
model_config = ConfigDict(from_attributes=True)
```

### Keep password out of read schemas

password should be accepted only in create/update payloads and never returned in API responses.

## Example Models

### User
- id
- email
- full_name
- hashed_password
- role_id
- role relation
- created_at
- updated_at

### Role
- id
- name
- description
- users relation
- created_at
- updated_at

## Example Schemas

### User

```python
class UserCreate(BaseModel):
    email: EmailStr
    full_name: str | None = None
    password: str
    role_id: int | None = None
```

```python
class UserRead(BaseModel):
    id: int
    email: EmailStr
    full_name: str | None = None
    role_id: int | None = None
    role: RoleRead | None = None

    model_config = ConfigDict(from_attributes=True)
```

### Role

```python
class RoleCreate(BaseModel):
    name: str
    description: str | None = None
```

```python
class RoleRead(BaseModel):
    id: int
    name: str
    description: str | None = None

    model_config = ConfigDict(from_attributes=True)
```
## Common Commands

```bash
pip install -e .
alembic revision --autogenerate -m "initial migration"
alembic upgrade head
alembic downgrade -1
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `DATABASE_URL` | SQLAlchemy database connection string |

## License

This project is licensed under the MIT License.

See the [LICENSE](./LICENSE) file for details.