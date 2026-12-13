# Task Management API

## 1. Project Overview

The Task Management API is a RESTful web application developed using Python and FastAPI. It allows users to create, view, update, delete, search, and filter tasks.

The application uses SQLite as its database and SQLAlchemy as the ORM (Object Relational Mapper) to interact with database records.

## 2. Project Objectives

- Develop RESTful APIs using FastAPI.
- Perform CRUD operations on tasks.
- Store and manage task information using SQLite.
- Implement search and filtering functionality.
- Handle errors and validate API requests.
- Organize the application using a modular project structure.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API development |
| Uvicorn | ASGI server |
| SQLite | Database |
| SQLAlchemy | Database ORM |
| Pydantic | Data validation |
| Swagger UI | API testing and documentation |

## 4. Features

- Create new tasks.
- Retrieve all tasks.
- Retrieve a specific task using its ID.
- Update an existing task.
- Partially update task details.
- Delete tasks.
- Search tasks by title.
- Filter tasks by status and priority.
- Validate incoming request data.
- Handle errors such as task not found.

## 5. Task Information

Each task contains the following fields:

| Field | Description |
|---|---|
| id | Unique task ID |
| title | Task title |
| description | Task description |
| priority | Task priority (Low, Medium, High) |
| status | Task status (Pending, In Progress, Completed) |
| due_date | Task deadline |

## 6. Project Structure

```text
task-management-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   └── routers/
│       ├── __init__.py
│       └── tasks.py
│
├── venv/
├── requirements.txt
├── README.md
└── task_management.db
```

## 7. Installation and Setup

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project directory

```bash
cd task-management-api
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

## 8. Run the Application

Start the FastAPI server using:

```bash
uvicorn app.main:app --reload
```

The application will run at:

http://127.0.0.1:8000

## 9. API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Open the following URL in your browser:

http://127.0.0.1:8000/docs

### Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /health | Check API status |
| POST | /tasks/ | Create a task |
| GET | /tasks/ | Get all tasks |
| GET | /tasks/{task_id} | Get task by ID |
| PUT | /tasks/{task_id} | Update complete task |
| PATCH | /tasks/{task_id} | Partially update task |
| DELETE | /tasks/{task_id} | Delete a task |

### Search and Filtering

The API supports filtering tasks using query parameters.

Examples:

```text
/tasks/?status=Pending
/tasks/?priority=High
/tasks/?search=Python
/tasks/?status=Pending&priority=High
```

## 10. Database

SQLite is used to store task information.

SQLAlchemy manages database operations, while the application creates the required database table automatically when it starts.

## 11. Error Handling and Validation

The API handles common errors and validates incoming data.

Examples:

- 200 – Successful request.
- 201 – Resource created (if configured by the endpoint).
- 404 – Task not found.
- 422 – Request validation error.

## 12. Future Enhancements

- User registration and authentication.
- JWT-based authorization.
- Task deadlines and reminders.
- Pagination for large task lists.
- Frontend integration using React.

## 13. Author

Developed as a Python Backend Development project using FastAPI, SQLAlchemy, and SQLite.