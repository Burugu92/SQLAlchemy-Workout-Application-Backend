from datetime import date

from app import app
from models import db, Workout, Exercise, WorkoutExercise


with app.app_context():
    print("Seeding database...")

    # Reset the database

    db.drop_all()
    db.create_all()

    # create exercises

    squat = Exercise(
        name="Squat",
        category="Strength",
        equipment_needed=True
    )

    pushup = Exercise(
        name="Push-up",
        category="Bodyweight",
        equipment_needed=False
    )

    plank = Exercise(
        name="Plank",
        category="Core",
        equipment_needed=False
    )

    db.session.add_all([squat, pushup, plank])
    db.session.commit()

    # create workouts

    workout1 = Workout(
        date=date(2026, 4, 18),
        duration_minutes=45,
        notes="Leg day focus"
    )

    workout2 = Workout(
        date=date(2026, 4, 19),
        duration_minutes=30,
        notes="Core + upper body"
    )

    db.session.add_all([workout1, workout2])
    db.session.commit()

    # link exercises to workouts with details
    
    we1 = WorkoutExercise(
        workout_id=workout1.id,
        exercise_id=squat.id,
        reps=10,
        sets=4
    )

    we2 = WorkoutExercise(
        workout_id=workout1.id,
        exercise_id=plank.id,
        duration_seconds=60
    )

    we3 = WorkoutExercise(
        workout_id=workout2.id,
        exercise_id=pushup.id,
        reps=15,
        sets=3
    )

    we4 = WorkoutExercise(
        workout_id=workout2.id,
        exercise_id=plank.id,
        duration_seconds=90
    )

    db.session.add_all([we1, we2, we3, we4])
    db.session.commit()

    print("Seeding complete!")