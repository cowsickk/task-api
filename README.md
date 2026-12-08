
# Task Management API

A simple Task Management REST API developed using Python and FastAPI.

## Features

- Create a task (POST)
- View all tasks (GET)
- View a task by ID (GET)
- Update a task (PUT)
- Delete a task (DELETE)
- Health check endpoint

## Technologies Used

- Python
- FastAPI
- Uvicorn

## Installation

Clone the repository:

```bash
git clone https://github.com/cowsickk/task-api.git
```

Move into the project folder:

```bash
cd task-api
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install fastapi uvicorn
```

## Run the Application

```bash
uvicorn main:app --reload
```

## API Documentation

Open:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Home |
| GET | /health | Health check |
| GET | /tasks | View all tasks |
| GET | /tasks/{task_id} | View one task |
| POST | /tasks | Create task |
| PUT | /tasks/{task_id} | Update task |
| DELETE | /tasks/{task_id} | Delete task |

## Author

Cowsic K K
