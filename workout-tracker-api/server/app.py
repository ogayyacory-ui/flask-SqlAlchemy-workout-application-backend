import os 
from datetime import datetime
from flask import Flask, jsonify, request, make_response
from flask_migrate import Migrate
from marshmallow import ValidationError


from models import db, WorkoutExercise, Workout
from schemas import WorkoutSchema, WorkoutExerciseSchema, ExerciseSchema, ExerciseDetailsSchema

# Initialize Flask app
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)