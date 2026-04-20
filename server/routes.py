from flask import request, make_response

from models import db, Workout, Exercise, WorkoutExercise
from schemas import (
    workout_schema,
    workouts_schema,
    exercise_schema,
    exercises_schema,
    workout_exercise_schema
)


def register_routes(app):

    # Home Route
    @app.route('/')
    def home():
        return {"message": "Workout API is running"}


    # workout routes

    @app.route('/workouts', methods=['GET'])
    def get_workouts():
        workouts = Workout.query.all()
        return make_response(workouts_schema.dump(workouts), 200)


    @app.route('/workouts/<int:id>', methods=['GET'])
    def get_workout(id):
        workout = Workout.query.get(id)

        if not workout:
            return {"error": "Workout not found"}, 404

        return make_response(workout_schema.dump(workout), 200)


    @app.route('/workouts', methods=['POST'])
    def create_workout():
        data = request.get_json()

        try:
            workout = workout_schema.load(data)
            db.session.add(workout)
            db.session.commit()

            return make_response(workout_schema.dump(workout), 201)

        except Exception as e:
            return {"error": str(e)}, 400


    @app.route('/workouts/<int:id>', methods=['DELETE'])
    def delete_workout(id):
        workout = Workout.query.get(id)

        if not workout:
            return {"error": "Workout not found"}, 404

        db.session.delete(workout)
        db.session.commit()

        return {"message": "Workout deleted"}, 200


    # exercise routes

    @app.route('/exercises', methods=['GET'])
    def get_exercises():
        exercises = Exercise.query.all()
        return make_response(exercises_schema.dump(exercises), 200)


    @app.route('/exercises/<int:id>', methods=['GET'])
    def get_exercise(id):
        exercise = Exercise.query.get(id)

        if not exercise:
            return {"error": "Exercise not found"}, 404

        return make_response(exercise_schema.dump(exercise), 200)


    @app.route('/exercises', methods=['POST'])
    def create_exercise():
        data = request.get_json()

        try:
            exercise = exercise_schema.load(data)
            db.session.add(exercise)
            db.session.commit()

            return make_response(exercise_schema.dump(exercise), 201)

        except Exception as e:
            return {"error": str(e)}, 400


    @app.route('/exercises/<int:id>', methods=['DELETE'])
    def delete_exercise(id):
        exercise = Exercise.query.get(id)

        if not exercise:
            return {"error": "Exercise not found"}, 404

        db.session.delete(exercise)
        db.session.commit()

        return {"message": "Exercise deleted"}, 200


    # workout_exercise routes (stretch goal)

    @app.route('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises', methods=['POST'])
    def add_exercise_to_workout(workout_id, exercise_id):
        workout = Workout.query.get(workout_id)
        exercise = Exercise.query.get(exercise_id)

        if not workout or not exercise:
            return {"error": "Workout or Exercise not found"}, 404

        data = request.get_json()

        try:
            new_entry = WorkoutExercise(
                workout_id=workout_id,
                exercise_id=exercise_id,
                reps=data.get("reps"),
                sets=data.get("sets"),
                duration_seconds=data.get("duration_seconds")
            )

            db.session.add(new_entry)
            db.session.commit()

            return make_response(workout_exercise_schema.dump(new_entry), 201)

        except Exception as e:
            return {"error": str(e)}, 400