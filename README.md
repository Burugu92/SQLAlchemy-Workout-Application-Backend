# Workout Tracker API

## Description

A RESTful backend API for a personal trainer workout tracking application, built with Flask, SQLAlchemy, and Marshmallow. The API allows trainers to create and manage workouts and reusable exercises, and track performance details (sets, reps, duration) each time an exercise is added to a workout.

Data integrity is enforced at three levels: database table constraints, SQLAlchemy model validations, and Marshmallow schema validations.

---

## Installation

**Prerequisites:** Python 3.8.13+, Pipenv, Git

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd SQLAlchemy-Workout-Application-Backend

# 2. Install dependencies
pipenv install

# 3. Activate the virtual environment
pipenv shell

# 4. Navigate into the server directory
cd server

# 5. Initialize the database
flask db init
flask db migrate -m "initial migration"
flask db upgrade head

# 6. Seed the database with example data
python seed.py
```

---

## Running the Application

```bash
# From the server/ directory with the virtual environment active
flask run --port 5555

# Or alternatively
python app.py
```

The API will be available at `http://127.0.0.1:5555`.

---

## Running Tests

```bash
# From the project root directory
pytest
```

---

## API Endpoints

### Workouts

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/workouts` | Returns a list of all workouts |
| `GET` | `/workouts/<id>` | Returns a single workout by ID, including its associated exercises with sets, reps, and duration |
| `POST` | `/workouts` | Creates a new workout |
| `DELETE` | `/workouts/<id>` | Deletes a workout and its associated workout-exercise records |

**POST /workouts — Request Body**
```json
{
  "date": "2025-04-01",
  "duration_minutes": 60,
  "notes": "Optional session notes"
}
```

---

### Exercises

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/exercises` | Returns a list of all exercises |
| `GET` | `/exercises/<id>` | Returns a single exercise by ID, including its associated workouts |
| `POST` | `/exercises` | Creates a new exercise |
| `DELETE` | `/exercises/<id>` | Deletes an exercise and its associated workout-exercise records |

**POST /exercises — Request Body**
```json
{
  "name": "Barbell Back Squat",
  "category": "strength",
  "equipment_needed": true
}
```

Accepted categories: `strength`, `cardio`, `flexibility`, `balance`, `plyometrics`

---

### Workout Exercises (Join Table)

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Adds an exercise to a workout with optional performance details |

**Request Body (all fields optional)**
```json
{
  "sets": 4,
  "reps": 8,
  "duration_seconds": null
}
```

---

## Validations

### Table Constraints
- `exercises.name` — must be unique across all exercises
- `workouts.duration_minutes` — must be greater than 0 (CHECK constraint)
- `workout_exercises(workout_id, exercise_id)` — unique pair; an exercise can only appear once per workout
- `workout_exercises.sets`, `reps`, `duration_seconds` — must be greater than 0 if provided (CHECK constraints)

### Model Validations
- Exercise `name` — cannot be blank; must be at least 2 characters
- Exercise `category` — must be one of the accepted values
- Workout `duration_minutes` — must be a positive integer, maximum 600
- Workout `date` — cannot be set to a future date
- WorkoutExercise `sets`, `reps`, `duration_seconds` — must be positive integers if provided

### Schema Validations
The same rules are enforced at the API input layer via Marshmallow, returning descriptive 400 errors before any data reaches the database.

---

## Project Structure

```
SQLAlchemy-Workout-Application-Backend/
├── conftest.py          # Pytest path configuration
├── Pipfile              # Project dependencies
├── Pipfile.lock
├── README.md
├── server/
│   ├── app.py           # Flask application and route definitions
│   ├── models.py        # SQLAlchemy models with constraints and validations
│   ├── schemas.py       # Marshmallow schemas with validations
│   └── seed.py          # Database seed script
└── tests/
    └── test_app.py      # Pytest test suite
```
