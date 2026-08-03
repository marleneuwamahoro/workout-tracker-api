from flask import Flask, jsonify, request
from flask_migrate import Migrate

from config import Config
from models import db, Workout, Exercise, WorkoutExercise

from schemas import (
    workout_schema,
    workouts_schema,
    exercise_schema,
    exercises_schema,
    workout_exercise_schema
)
app = Flask(__name__)

app.config.from_object(Config)


db.init_app(app)

migrate = Migrate(app, db)



# @app.route("/")
# def home():

#     return jsonify({
#         "message": "Workout API is running"
#     })


@app.route("/workouts", methods=["GET"])
def get_workouts():

    workouts = Workout.query.all()

    return jsonify(
        workouts_schema.dump(workouts)
    ), 200

@app.route("/workouts/<int:id>", methods=["GET"])
def get_workout(id):

    workout = Workout.query.get(id)

    if not workout:
        return jsonify({
            "message": "Workout not found"
        }), 404

    return jsonify(
        workout_schema.dump(workout)
    ), 200

@app.route("/workouts", methods=["POST"])
def create_workout():

    data = request.get_json()

    workout = Workout(
        name=data["name"],
        difficulty=data["difficulty"],
        duration=data["duration"]
    )

    db.session.add(workout)
    db.session.commit()

    return jsonify(
        workout_schema.dump(workout)
    ), 201


@app.route("/workouts/<int:id>", methods=["DELETE"])
def delete_workout(id):

    workout = Workout.query.get(id)

    if not workout:
        return jsonify({
            "message": "Workout not found"
        }), 404

    db.session.delete(workout)
    db.session.commit()

    return jsonify({
        "message": "Workout deleted successfully"
    }), 200


@app.route("/exercises", methods=["GET"])
def get_exercises():

    exercises = Exercise.query.all()

    return jsonify(
        exercises_schema.dump(exercises)
    ), 200

@app.route("/exercises/<int:id>", methods=["GET"])
def get_exercise(id):

    exercise = Exercise.query.get(id)

    if not exercise:
        return jsonify({
            "message": "Exercise not found"
        }), 404

    return jsonify(
        exercise_schema.dump(exercise)
    ), 200
@app.route("/exercises", methods=["POST"])
def create_exercise():

    data = request.get_json()

    exercise = Exercise(
        name=data["name"],
        muscle_group=data["muscle_group"],
        equipment=data["equipment"]
    )

    db.session.add(exercise)
    db.session.commit()

    return jsonify(
        exercise_schema.dump(exercise)
    ), 201

@app.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):

    exercise = Exercise.query.get(id)

    if not exercise:
        return jsonify({
            "message": "Exercise not found"
        }), 404

    db.session.delete(exercise)
    db.session.commit()

    return jsonify({
        "message": "Exercise deleted successfully"
    }), 200


@app.route(
    "/workouts/<int:workout_id>/exercises/<int:exercise_id>",
    methods=["POST"]
)
def add_exercise_to_workout(workout_id, exercise_id):

    workout = Workout.query.get(workout_id)
    exercise = Exercise.query.get(exercise_id)

    if not workout:
        return jsonify({
            "message": "Workout not found"
        }), 404

    if not exercise:
        return jsonify({
            "message": "Exercise not found"
        }), 404

    data = request.get_json()

    workout_exercise = WorkoutExercise(
        workout_id=workout.id,
        exercise_id=exercise.id,
        sets=data["sets"],
        reps=data.get("reps"),
        duration=data.get("duration")
    )

    db.session.add(workout_exercise)
    db.session.commit()

    return jsonify(
        workout_exercise_schema.dump(workout_exercise)
    ), 201


@app.route("/")
def home():

    return jsonify({
        "message": "Workout Application API"
    })



if __name__ == "__main__":

    app.run(debug=True)