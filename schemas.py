from marshmallow import fields, validate
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema

from models import Workout, Exercise, WorkoutExercise


class ExerciseSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Exercise
        load_instance = True
        include_fk = True

    name = fields.String(
        required=True,
        validate=validate.Length(min=3, max=100)
    )

    muscle_group = fields.String(
        required=True,
        validate=validate.Length(min=2)
    )

    equipment = fields.String(
        required=True,
        validate=validate.Length(min=2)
    )


class WorkoutExerciseSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = WorkoutExercise
        load_instance = True
        include_fk = True

    sets = fields.Integer(
        required=True,
        validate=validate.Range(min=1)
    )

    reps = fields.Integer(
        validate=validate.Range(min=1)
    )

    duration = fields.Integer(
        validate=validate.Range(min=1)
    )
workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)

class WorkoutSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Workout
        load_instance = True

    name = fields.String(
        required=True,
        validate=validate.Length(min=3, max=100)
    )

    difficulty = fields.String(
        required=True,
        validate=validate.OneOf(
            ["Easy", "Medium", "Hard"]
        )
    )

    duration = fields.Integer(
        required=True,
        validate=validate.Range(min=1)
    )

    workout_exercises = fields.Nested(
        WorkoutExerciseSchema,
        many=True
    )
    