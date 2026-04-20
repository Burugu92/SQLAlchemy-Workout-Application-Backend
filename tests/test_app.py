import pytest
from app import app
from models import db


@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    with app.app_context():
        db.create_all()

        client = app.test_client()

        yield client

        db.session.remove()
        db.drop_all()


# Helper functions to create test data

def create_exercise(client):
    return client.post('/exercises', json={
        "name": "Push Up",
        "category": "strength",
        "equipment_needed": False
    })


def create_workout(client):
    return client.post('/workouts', json={
        "date": "2025-01-15",
        "duration_minutes": 30,
        "notes": "Morning workout"
    })


# Exercise Tests

def test_create_exercise(client):
    res = create_exercise(client)
    assert res.status_code == 201
    data = res.get_json()
    assert data["name"] == "Push Up"
    assert "id" in data


def test_get_exercises(client):
    create_exercise(client)

    res = client.get('/exercises')
    assert res.status_code == 200

    data = res.get_json()
    assert isinstance(data, list)
    assert len(data) == 1


def test_delete_exercise(client):
    create_exercise(client)

    res = client.delete('/exercises/1')
    assert res.status_code == 200


# Workout Tests

def test_create_workout(client):
    res = create_workout(client)
    assert res.status_code == 201

    data = res.get_json()
    assert data["duration_minutes"] == 30


def test_get_workouts(client):
    create_workout(client)

    res = client.get('/workouts')
    assert res.status_code == 200

    data = res.get_json()
    assert isinstance(data, list)
    assert len(data) == 1


def test_delete_workout(client):
    create_workout(client)

    res = client.delete('/workouts/1')
    assert res.status_code == 200


# Joint Tests

def test_add_exercise_to_workout(client):
    create_exercise(client)
    create_workout(client)

    res = client.post(
        '/workouts/1/exercises/1/workout_exercises',
        json={"reps": 10, "sets": 3}
    )

    assert res.status_code == 201

    data = res.get_json()
    assert data["reps"] == 10
    assert data["sets"] == 3


# Validation Tests

def test_invalid_workout_duration(client):
    res = client.post('/workouts', json={
        "date": "2025-01-15",
        "duration_minutes": -10
    })

    assert res.status_code == 400


def test_invalid_exercise_name(client):
    res = client.post('/exercises', json={
        "name": "A",
        "category": "strength",
        "equipment_needed": False
    })

    assert res.status_code == 400