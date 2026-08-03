# Flask SQLAlchemy Workout Application Backend

## Project Description

This project is a RESTful API built with Flask, SQLAlchemy, Marshmallow, and Flask-Migrate for managing workouts and exercises.

The API allows personal trainers to:

- Create workouts
- View workouts
- Delete workouts
- Create reusable exercises
- View exercises
- Delete exercises
- Add exercises to workouts with sets, reps, or duration

The project demonstrates REST API development, database relationships, serialization, validation, migrations, and testing using Flask.

---

## Technologies Used

- Python 3
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Marshmallow
- SQLite
- Pytest
- Git & GitHub

---

## Project Structure

```
Flask SQLAlchemy Workout Application Backend/
│
├── app.py
├── config.py
├── models.py
├── schemas.py
├── seed.py
├── Pipfile
├── Pipfile.lock
├── README.md
├── migrations/
├── tests/
│   ├── conftest.py
│   ├── test_workouts.py
│   └── test_exercises.py
└── instance/
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Move into the project directory

```bash
cd Flask SQLAlchemy Workout Application Backend
```

Install dependencies

```bash
pipenv install
```

Activate the virtual environment

```bash
pipenv shell
```

---

## Database Setup

Initialize migrations

```bash
flask --app app db init
```

Create migration

```bash
flask --app app db migrate -m "Initial migration"
```

Apply migration

```bash
flask --app app db upgrade
```

---

## Seed the Database

Populate the database with sample workouts and exercises.

```bash
python seed.py
```

---

## Run the Application

Start the Flask server

```bash
flask --app app run
```

The API runs at

```
http://127.0.0.1:5000
```

---

# API Endpoints

## Workout Endpoints

### Get all workouts

```
GET /workouts
```

### Get one workout

```
GET /workouts/<id>
```

### Create workout

```
POST /workouts
```

Example

```json
{
    "name": "Morning Workout",
    "difficulty": "Easy",
    "duration": 45
}
```

### Delete workout

```
DELETE /workouts/<id>
```

---

## Exercise Endpoints

### Get all exercises

```
GET /exercises
```

### Get one exercise

```
GET /exercises/<id>
```

### Create exercise

```
POST /exercises
```

Example

```json
{
    "name": "Push Up",
    "muscle_group": "Chest",
    "equipment": "None"
}
```

### Delete exercise

```
DELETE /exercises/<id>
```

---

## Workout Exercise Endpoint

### Add an exercise to a workout

```
POST /workouts/<workout_id>/exercises/<exercise_id>
```

Example

```json
{
    "sets": 3,
    "reps": 12
}
```

---

## Validation

The application includes validation using Marshmallow and SQLAlchemy.

Examples include:

- Required fields
- Minimum and maximum text length
- Difficulty must be:
  - Easy
  - Medium
  - Hard
- Duration must be greater than 0
- Sets must be greater than 0
- Reps must be greater than 0

---

## Testing

Run all tests

```bash
pytest
```

---

## Git Workflow

This project follows a feature branch workflow.

Feature branches include:

- feature/models
- feature/routes
- feature/schemas
- feature/seed
- feature/tests
- feature/documentation

Each feature is committed separately before being merged into the main branch.

---

## Author

Marlene Uwamahoro

Software Engineering Student

GitHub:
https://github.com/marleneuwamahoro