from marshmallow import Schema, fields, validates, ValidationError, post_load
from models import Workout, Exercise, WorkoutExercise


# workout exercise schema 

class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(required=True)
    exercise_id = fields.Int(required=True)

    reps = fields.Int()
    sets = fields.Int()
    duration_seconds = fields.Int()

    # Nested (lightweight to avoid recursion)
    exercise = fields.Nested(lambda: ExerciseSchema(only=("id", "name", "category")))
    workout = fields.Nested(lambda: WorkoutSchema(only=("id", "date")))

    # Schema Validations
    @validates("reps")
    def validate_reps(self, value):
        if value is not None and value < 0:
            raise ValidationError("Reps must be >= 0")

    @validates("sets")
    def validate_sets(self, value):
        if value is not None and value < 0:
            raise ValidationError("Sets must be >= 0")

    @validates("duration_seconds")
    def validate_duration(self, value):
        if value is not None and value < 0:
            raise ValidationError("Duration must be >= 0")

    @post_load
    def make_workout_exercise(self, data, **kwargs):
        return WorkoutExercise(**data)


# exercise schema

class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)
    category = fields.Str(required=True)
    equipment_needed = fields.Bool(required=True)

    # Show workouts that include this exercise (lightweight to avoid recursion)
    workouts = fields.Nested(
        lambda: WorkoutSchema(only=("id", "date", "duration_minutes")),
        many=True
    )

    # Schema Validations
    @validates("name")
    def validate_name(self, value):
        if len(value) < 2:
            raise ValidationError("Name must be at least 2 characters long")

    @validates("category")
    def validate_category(self, value):
        if not value.strip():
            raise ValidationError("Category cannot be empty")

    @post_load
    def make_exercise(self, data, **kwargs):
        return Exercise(**data)


# workout schema 

class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True)
    duration_minutes = fields.Int(required=True)
    notes = fields.Str()

    # Show exercises with details about the workout_exercise association
    workout_exercises = fields.Nested(
        WorkoutExerciseSchema,
        many=True,
        exclude=("workout", "workout_id", "exercise_id")  # prevent circular reference
    )

    # Also include exercises (clean view)
    exercises = fields.Nested(
        ExerciseSchema,
        many=True,
        only=("id", "name", "category")
    )

    # Schema Validations
    @validates("duration_minutes")
    def validate_duration(self, value):
        if value <= 0:
            raise ValidationError("Duration must be greater than 0")

    @post_load
    def make_workout(self, data, **kwargs):
        return Workout(**data)


# schema instances for serialization/deserialization

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)