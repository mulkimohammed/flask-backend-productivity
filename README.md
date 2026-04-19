# Productivity App Backend

A secure Flask API for managing personal tasks.

## Features
- Full User Authentication (Signup/Login) using Flask-Bcrypt and sessions
- CRUD operations for a "Tasks" resource
- Users can only view or edit their own tasks (authorization enforced)
- Pagination implemented for the task index route

## Setup Instructions
1. Install dependencies:
   pipenv install

2. Enter the virtual environment:
   pipenv shell

3. Set Flask app:
   export FLASK_APP=app.py

4. Initialize the database:
   flask db init
   flask db migrate -m "initial migration"
   flask db upgrade

5. Run the app:
   python app.py

## Endpoints

### Authentication
- POST `/signup` - Create a new account
- POST `/login` - Authenticate a user

### Tasks
- GET `/tasks` - Retrieve user tasks (paginated)
- POST `/tasks` - Create a new task
- GET `/tasks/<id>` - Get a single task
- PATCH `/tasks/<id>` - Update a task
- DELETE `/tasks/<id>` - Delete a task