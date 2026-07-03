# BuildableLabs Todo API

FastAPI backend for a simple Todo API. The app uses SQLAlchemy for database access and Supabase PostgreSQL as the database.

## Tech Stack

- FastAPI
- SQLAlchemy
- Pydantic
- Supabase PostgreSQL
- Uvicorn

## Setup

1. Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root:

```env
db_uri=postgresql://postgres.your-project-ref:your-password@aws-0-your-region.pooler.supabase.com:6543/postgres
```

This project reads the database connection string from `db_uri`. Use your Supabase PostgreSQL connection string here.

4. Run the API:

```bash
uvicorn src.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API docs:

```text
http://127.0.0.1:8000/docs
```

## Environment Variables

| Name | Required | Description |
| --- | --- | --- |
| `db_uri` | Yes | Supabase PostgreSQL database connection string used by SQLAlchemy. |

See `.env-example` for a dummy reference file.

## Database

The app uses Supabase PostgreSQL. On startup, `src.config.init_db()` runs:

```python
Base.metadata.create_all(bind=engine)
```

This creates the `todos` table if it does not already exist.

## Todo Model

```json
{
  "id": 1,
  "title": "Learn FastAPI",
  "description": "Build a todo API",
  "completed": false
}
```

## API Routes

### Health Check

```http
GET /
```

Response:

```json
{
  "Hello": "World"
}
```

### Get All Todos

```http
GET /api/todos
```

Response:

```json
[
  {
    "id": 1,
    "title": "Learn FastAPI",
    "description": "Build a todo API",
    "completed": false
  }
]
```

### Create Todo

```http
POST /api/todos
```

Request body:

```json
{
  "title": "Learn FastAPI",
  "description": "Build a todo API",
  "completed": false
}
```

Response:

```json
{
  "id": 1,
  "title": "Learn FastAPI",
  "description": "Build a todo API",
  "completed": false
}
```

Note: Do not send `id` while creating a todo. The database generates it after saving.

### Update Todo

```http
PUT /api/todos/{todo_id}
```

Example:

```http
PUT /api/todos/1
```

Request body:

```json
{
  "title": "Learn FastAPI deeply",
  "description": "Update the todo API",
  "completed": true
}
```

Success response:

```json
{
  "id": 1,
  "title": "Learn FastAPI deeply",
  "description": "Update the todo API",
  "completed": true
}
```

Not found response:

```json
{
  "status": 404,
  "error": "Todo Not Found"
}
```

### Delete Todo

```http
DELETE /api/todos/{todo_id}
```

Example:

```http
DELETE /api/todos/1
```

Success response:

```json
{
  "id": 1,
  "title": "Learn FastAPI",
  "description": "Build a todo API",
  "completed": false
}
```

Not found response:

```json
{
  "status": 404,
  "error": "Todo Not Found"
}
```

## Project Structure

```text
src/
  api/
    todo.py
  db/
    base.py
    session.py
  models/
    todo.py
  schemas/
    error.py
    todo.py
  config.py
  main.py
```
