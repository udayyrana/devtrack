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

---
<img width="940" height="608" alt="image" src="https://github.com/user-attachments/assets/681e150a-a5d7-4bfc-ae39-35334f33246e" />

<img width="940" height="541" alt="image" src="https://github.com/user-attachments/assets/21364cdb-60aa-4392-ad30-3d4decaeadf6" />

<img width="940" height="551" alt="image" src="https://github.com/user-attachments/assets/dd76f9ed-1664-4c0a-af78-5e1183cedff1" />

