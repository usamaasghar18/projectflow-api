# ProjectFlow API

A project and task management REST API built using Python,
FastAPI, and PostgreSQL.

## Project Overview

ProjectFlow API is a backend application designed to help
users manage workspaces, projects, tasks, and team members.

The project follows a layered architecture with separation
of concerns, maintainability, and scalability in mind.

## Technology Stack

- Python
- FastAPI
- PostgreSQL (planned integration)
- SQLAlchemy
- Pydantic
- Uvicorn
- Git and GitHub

## Planned Features

- User registration and authentication
- Workspace management
- Project management
- Task management
- Role-based access control
- Task assignment
- Search, filtering, and pagination
- Notifications
- Automated testing

## Project Architecture

- API Layer
- Service Layer
- Repository Layer
- Database Layer

## Getting Started

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment (Windows Git Bash):

```bash
source venv/Scripts/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
uvicorn app.main:app --reload
```

## API Endpoints

| Method | Endpoint | Description              |
| ------ | -------- | ------------------------ |
| GET    | /        | Welcome endpoint         |
| GET    | /health  | Application health check |
| GET    | /info    | Project information      |

## API Documentation

http://127.0.0.1:8000/docs

## Project Status

Under active development.
