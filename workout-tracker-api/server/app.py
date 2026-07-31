import os 
from datetime import datetime
from flask import Flask, jsonify, request, make_response
from flask_migrate import Migrate
from marshmallow import ValidationError


from models import db, WorkoutExercise, Workout, Exercise
from schemas import WorkoutSchema, WorkoutExerciseSchema, ExerciseSchema, ExerciseDetailSchema

# Initialize Flask app
app = Flask(__name__)
# Allow an environment-provided DATABASE_URL, otherwise fall back to a local SQLite file
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///test.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

# Note: table creation is handled via migrations in production; avoid create_all() here

# Initialize Schemas
exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)
exercise_detail_schema = ExerciseDetailSchema()

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)

@app.errorhandler(ValidationError)
def handle_validation_error(error):
    return make_response(jsonify({"errors": error.messages}), 404)

# --- WORKOUT ENDPOINTS ---

@app.route('/workouts', methods=['GET'])
def get_workouts():
    workouts = Workout.query.all()
    return make_response(jsonify(workouts_schema.dump(workouts)), 200)

@app.route('/workouts/<int:id>', methods=['GET'])
def get_workout_by_id(id):
    workout = Workout.query.get(id)
    if not workout:
        return make_response(jsonify({"error": "Workout not found"}), 404)
    return make_response(jsonify(workout_schema.dump(workout)), 200)

@app.route('/workouts', methods=['POST'])
def create_workout():
    json_data = request.get_json()
    if not json_data:
        return make_response(jsonify({"error": "No input data provided"}), 400)

    try:
        data = workout_schema.load(json_data)
        new_workout = Workout(
            date=data['date'],
            duration_minutes=data['duration_minutes'],
            notes=data.get('notes')
        )
        db.session.add(new_workout)
        db.session.commit()
        return make_response(jsonify(workout_schema.dump(new_workout)), 201)
    except ValidationError as err:
        return make_response(jsonify({"errors": err.messages}), 422)
    except Exception as e:
        db.session.rollback()
        return make_response(jsonify({"error": str(e)}), 400)

@app.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):
    workout = Workout.query.get(id)
    if not workout:
        return make_response(jsonify({"error": "Workout not found"}), 404)

    # Stretch Goal: Cascading deletes on WorkoutExercises handled by relationship setup
    db.session.delete(workout)
    db.session.commit()
    return make_response(jsonify({"message": "Workout and associated records deleted"}), 200)

# --- EXERCISE ENDPOINTS ---

@app.route('/exercises', methods=['GET'])
def get_exercises():
    exercises = Exercise.query.all()
    return make_response(jsonify(exercises_schema.dump(exercises)), 200)

@app.route('/exercises/<int:id>', methods=['GET'])
def get_exercise_by_id(id):
    exercise = Exercise.query.get(id)
    if not exercise:
        return make_response(jsonify({"error": "Exercise not found"}), 404)
    return make_response(jsonify(exercise_detail_schema.dump(exercise)), 200)

@app.route('/exercises', methods=['POST'])
def create_exercise():
    json_data = request.get_json()
    if not json_data:
        return make_response(jsonify({"error": "No input data provided"}), 400)

    try:
        data = exercise_schema.load(json_data)
        new_exercise = Exercise(
            name=data['name'],
            category=data['category'],
            equipment_needed=data['equipment_needed']
        )
        db.session.add(new_exercise)
        db.session.commit()
        return make_response(jsonify(exercise_schema.dump(new_exercise)), 201)
    except ValidationError as err:
        return make_response(jsonify({"errors": err.messages}), 422)
    except Exception as e:
        db.session.rollback()
        return make_response(jsonify({"error": str(e)}), 400)

@app.route('/exercises/<int:id>', methods=['DELETE'])
def delete_exercise(id):
    exercise = Exercise.query.get(id)
    if not exercise:
        return make_response(jsonify({"error": "Exercise not found"}), 404)

    # Stretch Goal: Cascading deletes on WorkoutExercises handled by relationship setup
    db.session.delete(exercise)
    db.session.commit()
    return make_response(jsonify({"message": "Exercise and associated records deleted"}), 200)

# --- JOIN TABLE ENDPOINT ---
@app.route('/about', methods=['GET'])
def get_about():
    return make_response(jsonify({"message": "This is the Workout Tracker API"}), 200)

@app.route('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises', methods=['POST'])
def add_exercise_to_workout(workout_id, exercise_id):
    workout = Workout.query.get(workout_id)
    exercise = Exercise.query.get(exercise_id)

    if not workout or not exercise:
        return make_response(jsonify({"error": "Workout or Exercise not found"}), 404)

    json_data = request.get_json() or {}

    try:
        data = workout_exercise_schema.load(json_data)
        new_join = WorkoutExercise(
            workout_id=workout.id,
            exercise_id=exercise.id,
            reps=data.get('reps'),
            sets=data.get('sets'),
            duration_seconds=data.get('duration_seconds')
        )
        db.session.add(new_join)
        db.session.commit()
        return make_response(jsonify(workout_exercise_schema.dump(new_join)), 201)
    except ValidationError as err:
        return make_response(jsonify({"errors": err.messages}), 422)
    except Exception as e:
        db.session.rollback()
        return make_response(jsonify({"error": str(e)}), 400)

if __name__ == '__main__':
    app.run(port=5500, debug=True)