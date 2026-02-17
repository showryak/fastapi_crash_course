# FastAPI Crash Course

A modern, high-performance web framework for building APIs with Python using type hints.

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Project Setup

### 1. Create a Virtual Environment

Create a virtual environment to isolate project dependencies:

```bash
python -m venv .venv
```

### 2. Activate the Virtual Environment

**On Windows:**
```bash
.\.venv\Scripts\activate
```

**On macOS/Linux:**
```bash
source .venv/bin/activate
```

### 3. Install Dependencies

With the virtual environment activated, install required packages:

```bash
pip install -r requirements.txt
```

Or install the core dependencies manually:

```bash
pip install "fastapi[all]"
pip install "uvicorn[standard]"
```

## Project Structure

```
fastapi_crash_course/
├── app/
│   ├── routes/
│   │   └── issues.py          # API routes for issues
│   ├── schemas.py             # Pydantic models and schemas
│   └── storage.py             # Data persistence
├── main.py                    # FastAPI application entry point
├── what_is_fastapi.py         # FastAPI documentation and examples
├── requirements.txt           # Project dependencies
└── README.md                  # This file
```

## Running the Server

Make sure the virtual environment is activated, then start the development server:

```bash
uvicorn main:app --reload
```

The `--reload` flag enables auto-reload on file changes, perfect for development.

**Server will start at:** `http://127.0.0.1:8000`

## API Endpoints

### Health Check
- **GET** `/health` - Returns server health status

### Items
- **GET** `/items` - Retrieve all items
- **GET** `/items/{item_id}` - Retrieve a specific item by ID
- **POST** `/items` - Create a new item

### Issues
- **GET** `/api/v1/issues` - Retrieve all issues
- **GET** `/api/v1/issues/{issue_id}` - Retrieve a specific issue by ID
- **POST** `/api/v1/issues` - Create a new issue
- **PUT** `/api/v1/issues/{issue_id}` - Update an existing issue
- **DELETE** `/api/v1/issues/{issue_id}` - Delete an issue

## Interactive API Documentation

Once the server is running, you can access:

- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`

## Example API Usage

### Create an Item

```bash
curl -X POST "http://127.0.0.1:8000/items" \
  -H "Content-Type: application/json" \
  -d '{"name": "My Item", "description": "Item description"}'
```

Or with minimal data (defaults will be applied):

```bash
curl -X POST "http://127.0.0.1:8000/items" \
  -H "Content-Type: application/json" \
  -d '{}'
```

### Get All Items

```bash
curl "http://127.0.0.1:8000/items"
```

### Get a Specific Item

```bash
curl "http://127.0.0.1:8000/items/1"
```

## Stopping the Server

Press `Ctrl + C` in the terminal to stop the development server.

## Deactivating the Virtual Environment

When finished, deactivate the virtual environment:

```bash
deactivate
```

## Common Issues

### ModuleNotFoundError
Ensure the virtual environment is activated and all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Port Already in Use
If port 8000 is already in use, specify a different port:
```bash
uvicorn main:app --reload --port 8001
```

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Uvicorn Documentation](https://www.uvicorn.org/)
- [Pydantic Documentation](https://docs.pydantic.dev/)

## License

This is a learning project created as part of a FastAPI crash course.
