from flask import Flask, jsonify, request
from flask_migrate import Migrate

from config import Config
from models import db, Workout, Exercise, WorkoutExercise


app = Flask(__name__)

app.config.from_object(Config)


db.init_app(app)

migrate = Migrate(app, db)



@app.route("/")
def home():

    return jsonify({
        "message": "Workout API is running"
    })



if __name__ == "__main__":

    app.run(debug=True)