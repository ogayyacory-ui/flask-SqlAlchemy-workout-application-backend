from datetime import date
from app import app
from models import db, Workout, Exercise, WorkoutExercise


# Seed the database with some initial data
with app.app_context():
    print("Clearing the database...")
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()
