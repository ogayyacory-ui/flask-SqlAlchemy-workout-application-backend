from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates
from sqlalchemy import CheckConstraint
# Initialize the SQLAlchemy object
db = SQLAlchemy()
# Define the Exercise model
class Exercise(db.Model):
    __tablename__ = 'exercises'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False, unique=True)  # Table Constraint 1 & 2
    category = db.Column(db.String, nullable=False)
    equipment_needed = db.Column(db.Boolean, nullable=False, default=False)

    # Relationships
    workout_exercises = db.relationship(
        'WorkoutExercise',
        back_populates='exercise',
        cascade='all, delete-orphan'
    )
    workouts = db.relationship(
        'Workout',
        secondary='workout_exercises',
        back_populates='exercises',
        overlaps='workout_exercises'
    )

    # Model Validations
    @validates('name')
    def validate_name(self, key, name):
        if not name or not name.strip():
            raise ValueError("Exercise name cannot be empty.")
        if len(name.strip()) < 2:
            raise ValueError("Exercise name must be at least 2 characters long.")
        return name.strip()

    @validates('category')
    def validate_category(self, key, category):
        allowed_categories = ['Cardio', 'Strength', 'Flexibility', 'Balance', 'HIIT']
        if category not in allowed_categories:
            raise ValueError(f"Category must be one of: {', '.join(allowed_categories)}")
        return category

    def __repr__(self):
        return f"<Exercise {self.id}: {self.name}>"

# Define the Workout model
class Workout(db.Model):
    __tablename__ = 'workouts'

    # Table Constraint 3: Check constraint for positive duration
    __table_args__ = (
        CheckConstraint('duration_minutes > 0', name='check_duration_minutes_positive'),
    )

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text)

    # Relationships
    workout_exercises = db.relationship(
        'WorkoutExercise',
        back_populates='workout',
        cascade='all, delete-orphan',
        overlaps='workouts'
    )
    exercises = db.relationship(
        'Exercise',
        secondary='workout_exercises',
        back_populates='workouts',
        overlaps='workout_exercises'
    )

    # Model Validation
    @validates('duration_minutes')
    def validate_duration(self, key, duration_minutes):
        if duration_minutes is None or duration_minutes <= 0:
            raise ValueError("Workout duration must be a positive integer.")
        return duration_minutes

    def __repr__(self):
        return f"<Workout {self.id}: {self.date}>"


class WorkoutExercise(db.Model):
    __tablename__ = 'workout_exercises'

    # Table Constraint 4 & 5: Positive constraints on sets and reps
    __table_args__ = (
        CheckConstraint('sets >= 0', name='check_sets_non_negative'),
        CheckConstraint('reps >= 0', name='check_reps_non_negative'),
        CheckConstraint('duration_seconds >= 0', name='check_duration_seconds_non_negative'),
    )

    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey('workouts.id'), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey('exercises.id'), nullable=False)
    
    reps = db.Column(db.Integer, nullable=True)
    sets = db.Column(db.Integer, nullable=True)
    duration_seconds = db.Column(db.Integer, nullable=True)

    # Relationships (declare once, include overlaps to silence SAWarnings)
    workout = db.relationship('Workout', back_populates='workout_exercises', overlaps='exercises,workouts')
    exercise = db.relationship('Exercise', back_populates='workout_exercises', overlaps='exercises,workouts')

    # Model Validations
    @validates('reps', 'sets', 'duration_seconds')
    def validate_metrics(self, key, value):
        if value is not None and value < 0:
            raise ValueError(f"{key.replace('_', ' ').capitalize()} cannot be negative.")
        return value

    def __repr__(self):
        return f"<WorkoutExercise Workout:{self.workout_id} Exercise:{self.exercise_id}>"