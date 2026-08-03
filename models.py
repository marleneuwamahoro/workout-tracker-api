from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates


db = SQLAlchemy()



class WorkoutExercise(db.Model):

    __tablename__ = "workout_exercises"


    id = db.Column(
        db.Integer,
        primary_key=True
    )


    sets = db.Column(
        db.Integer,
        nullable=False
    )


    reps = db.Column(
        db.Integer,
        nullable=True
    )


    duration = db.Column(
        db.Integer,
        nullable=True
    )


    workout_id = db.Column(
        db.Integer,
        db.ForeignKey("workouts.id"),
        nullable=False
    )


    exercise_id = db.Column(
        db.Integer,
        db.ForeignKey("exercises.id"),
        nullable=False
    )


    workout = db.relationship(
        "Workout",
        back_populates="workout_exercises"
    )


    exercise = db.relationship(
        "Exercise",
        back_populates="workout_exercises"
    )



    @validates("sets")
    def validate_sets(self, key, value):

        if value < 1:
            raise ValueError(
                "Sets must be greater than zero"
            )

        return value




class Workout(db.Model):

    __tablename__ = "workouts"


    id = db.Column(
        db.Integer,
        primary_key=True
    )


    name = db.Column(
        db.String(100),
        nullable=False,
        unique=True
    )


    difficulty = db.Column(
        db.String(50),
        nullable=False
    )


    duration = db.Column(
        db.Integer,
        nullable=False
    )


    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="workout",
        cascade="all, delete-orphan"
    )



    @validates("duration")
    def validate_duration(self, key, value):

        if value <= 0:
            raise ValueError(
                "Duration must be positive"
            )

        return value



class Exercise(db.Model):

    __tablename__ = "exercises"


    id = db.Column(
        db.Integer,
        primary_key=True
    )


    name = db.Column(
        db.String(100),
        nullable=False,
        unique=True
    )


    muscle_group = db.Column(
        db.String(100),
        nullable=False
    )


    equipment = db.Column(
        db.String(100),
        nullable=False
    )


    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="exercise",
        cascade="all, delete-orphan"
    )


    @validates("name")
    def validate_name(self, key, value):

        if len(value.strip()) < 3:
            raise ValueError(
                "Exercise name too short"
            )

        return value