# DevTrack - Issue Tracking Backend

## How to Run the Project

### Install dependencies

pip install django

### Run migrations

python manage.py migrate

### Start server

python manage.py runserver

Server will run at:
http://127.0.0.1:8000/

---

## API Base URL

/api/

---

## Reporter Endpoints

POST /api/reporters/  
Create a new reporter

GET /api/reporters/  
Get all reporters

GET /api/reporters/?id=1  
Get reporter by ID

---

## Issue Endpoints

POST /api/issues/  
Create a new issue

GET /api/issues/  
Get all issues

GET /api/issues/?id=1  
Get issue by ID

GET /api/issues/?status=open  
Filter issues by status

Valid statuses:

- open
- in_progress
- resolved
- closed

---

## Design Decision

Instead of using a database, I used JSON files (issues.json and reporters.json) for storage as required in the assignment. This keeps the project simple and focused on API logic.

I also used OOP inheritance:

- Issue is the base class
- CriticalIssue and LowPriorityIssue override the describe() method to show priority-based messages

---

## Features

- Django REST-style API
- OOP concepts (inheritance, abstraction, polymorphism)
- JSON file storage
- Postman-testable endpoints
