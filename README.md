# Smart Task & Productivity Management System

A full-stack task and productivity management system built with **FastAPI**, **SQLModel**, **PostgreSQL**, **Redis**, and **Next.js**, featuring analytics, search, activity logs, and modular architecture.  

This project demonstrates the implementation of a scalable backend with clean code, modern RESTful APIs, and a simple frontend to interact with the system.

---

## Features

### Workspace Management
- Create, read, update, and delete workspaces
- Each workspace can have multiple tasks

### Task Management
- CRUD operations for tasks
- Filter tasks by workspace
- Task status management (pending/completed)

### Activity Logging (Unique Feature)
- Automatically log task creation and updates
- View activity history via `/activity` endpoint

### Analytics
- `/analytics` endpoint provides:
  - Total tasks
  - Completed tasks
  - Pending tasks

### Search
- Search tasks by title with case-insensitive matching

### Backend & Database
- FastAPI with SQLModel for database models
- PostgreSQL for persistent storage
- Redis for caching (optional)

### Frontend (Next.js)
- Fetch analytics data
- Display total, completed, and pending tasks
- Modular structure ready for further frontend expansion

### Architecture & Quality
- Modular project structure: `models`, `schemas`, `api/routes`
- Dependency injection for DB sessions
- Error handling and validation with Pydantic
- Ready for Dockerization

---

## Tech Stack

- **Backend:** FastAPI, SQLModel, PostgreSQL, Redis
- **Frontend:** Next.js
- **Containerization:** Docker, Docker Compose
- **Testing:** Pytest (optional)
- **Other:** Pydantic, Alembic (for migrations)

---
