from app import app
from models import db, Workout, Exercise, WorkoutExercise

with app.app_context():

    print("Clearing database...")

    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    db.session.commit()

    print("Creating workouts...")

    workout1 = Workout(
        name="Leg Day",
        difficulty="Hard",
        duration=60
    )

    workout2 = Workout(
        name="Upper Body",
        difficulty="Medium",
        duration=45
    )

    workout3 = Workout(
        name="Cardio Blast",
        difficulty="Easy",
        duration=30
    )

    print("Creating exercises...")

    exercise1 = Exercise(
        name="Squat",
        muscle_group="Legs",
        equipment="Barbell"
    )

    exercise2 = Exercise(
        name="Bench Press",
        muscle_group="Chest",
        equipment="Barbell"
    )

    exercise3 = Exercise(
        name="Running",
        muscle_group="Full Body",
        equipment="Treadmill"
    )

    db.session.add_all([
        workout1,
        workout2,
        workout3,
        exercise1,
        exercise2,
        exercise3
    ])

    db.session.commit()

    print("Linking workouts and exercises...")

    link1 = WorkoutExercise(
        workout_id=workout1.id,
        exercise_id=exercise1.id,
        sets=4,
        reps=10
    )

    link2 = WorkoutExercise(
        workout_id=workout2.id,
        exercise_id=exercise2.id,
        sets=3,
        reps=12
    )

    link3 = WorkoutExercise(
        workout_id=workout3.id,
        exercise_id=exercise3.id,
        sets=1,
        duration=30
    )

    db.session.add_all([
        link1,
        link2,
        link3
    ])

    db.session.commit()

    print("Database seeded successfully!")