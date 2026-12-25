
# Student Task Management API

## 1. Project Overview

The Student Task Management API is a RESTful API designed to help students manage their academic tasks and deadlines.

It allows students to create, view, update, and delete tasks. Each task contains a title, description, subject, priority, status, and due date.

## 2. Main Features

- Create a new academic task.
- View all tasks.
- View a specific task using its ID.
- Update existing task information.
- Delete a task.
- Handle errors when a requested task does not exist.

## 3. Technologies Used

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pytest
- Postman
- Swagger UI

## 4. System Architecture

The Student Task Management API follows a three-layer architecture:

1. **Client Layer** – The user sends requests through Postman or a web browser.
2. **API Server Layer** – FastAPI receives requests, processes the data, and performs the required operations.
3. **Database Layer** – SQLite stores the student task records.

### System Flow

Client (Postman / Browser)
        |
        v
FastAPI Server
        |
        v
SQLAlchemy
        |
        v
SQLite Database

## 5. Installation and Setup

### Requirements

- Python
- Visual Studio Code
- Postman (for API testing)

### Installation Steps

1. Open the project folder in Visual Studio Code.
2. Open the terminal.
3. Create a virtual environment:

   python -m venv venv

4. Activate the virtual environment:

   .\venv\Scripts\Activate.ps1

5. Install the required packages:

   pip install -r requirements.txt

6. Start the API server:

   python -m uvicorn app.main:app --reload

7. Open the API documentation:

   http://127.0.0.1:8000/docs

## 6. API Endpoints

Base URL:

http://127.0.0.1:8000

### 1. Create a Task

- Method: POST
- Endpoint: /api/v1/tasks
- Purpose: Creates a new student task.

Example request:

{
  "title": "Complete Research Chapter 1",
  "description": "Finish the introduction",
  "subject": "Research",
  "priority": "High",
  "status": "Pending",
  "due_date": "2026-12-25"
}

Expected response: 201 Created

### 2. View All Tasks

- Method: GET
- Endpoint: /api/v1/tasks
- Purpose: Retrieves all saved tasks.

Expected response: 200 OK

### 3. View One Task

- Method: GET
- Endpoint: /api/v1/tasks/{task_id}
- Purpose: Retrieves a specific task using its ID.

Expected response: 200 OK

### 4. Update a Task

- Method: PUT
- Endpoint: /api/v1/tasks/{task_id}
- Purpose: Updates an existing task.

Example request:

{
  "status": "Completed",
  "priority": "Medium"
}

Expected response: 200 OK

### 5. Delete a Task

- Method: DELETE
- Endpoint: /api/v1/tasks/{task_id}
- Purpose: Deletes a task using its ID.

Expected response: 200 OK

## 7. Error Handling

The API provides error responses when a request cannot be completed.

### 404 Not Found

Occurs when the requested task ID does not exist.

Example response:

{
  "detail": "Task not found"
}

### 422 Unprocessable Entity

Occurs when the submitted request data does not meet the required validation rules.

For example:
- Missing required task title.
- Invalid date format.
- Title exceeds the allowed length.


## 8. Testing

The API was tested using automated tests with Pytest.

Five automated tests were created:

1. Create Task – Checks if a new task can be created.
2. Read Tasks – Checks if tasks can be retrieved.
3. Update Task – Checks if an existing task can be updated.
4. Delete Task – Checks if a task can be deleted.
5. Error Handling – Checks if the API returns a 404 error for a missing task.

### Test Result

All five automated tests passed successfully.

Command used:

python -m pytest -v

## 9. Design Choices

- **FastAPI:** Selected because it is beginner-friendly and automatically generates API documentation.
- **SQLite:** Selected because it is lightweight and does not require a separate database server.
- **SQLAlchemy:** Used to communicate with the SQLite database using Python objects.
- **Pytest:** Used to verify that the API endpoints work correctly.
- **RESTful Design:** Uses standard HTTP methods such as GET, POST, PUT, and DELETE.


## CI/CD Pipeline

### Tools Used
- Git and GitHub – Source code management.
- GitHub Actions – Automated testing and CI.
- Render – Cloud hosting and automatic deployment.
- FastAPI – REST API framework.
- Pytest – Automated testing.

### Deployment URL
https://student-task-api-hbpb.onrender.com

### API Documentation
https://student-task-api-hbpb.onrender.com/docs

### CI/CD Workflow
1. Developer makes changes to the API.
2. Changes are pushed to the GitHub main branch.
3. GitHub Actions automatically runs the automated tests.
4. If all tests pass, Render deploys the updated application.
5. A health check verifies that the deployed API is responding.

### How to Trigger the Pipeline
1. Open the project in Visual Studio Code.
2. Make a code change.
3. Save the changes.
4. Run the following commands:

   git add .
   
   git commit -m "Update API"
   
   git push origin main

5. Open the GitHub repository and select Actions.
6. Check the CI/CD workflow results.

### Testing
The project includes five automated tests covering:
- Create task
- Read tasks
- Update task
- Delete task
- Task not found error
