from marshmallow import Schema, fields, validate, validates, ValidationError
from models import Exercise, Workout, WorkoutExercise


class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    # Schema Validation 1: Length check
    name = fields.Str(required=True, validate=validate.Length(min=2, max=100))
    # Schema Validation 2: Predefined choices
    category = fields.Str(
        required=True, 
        validate=validate.OneOf(['Cardio', 'Strength', 'Flexibility', 'Balance', 'HIIT'])
    )
    equipment_needed = fields.Bool(required=True)


class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(dump_only=True)
    exercise_id = fields.Int(dump_only=True)
    # Schema Validation 3: Range limits
    reps = fields.Int(validate=validate.Range(min=0, max=1000), allow_none=True)
    sets = fields.Int(validate=validate.Range(min=0, max=100), allow_none=True)
    duration_seconds = fields.Int(validate=validate.Range(min=0, max=86400), allow_none=True)
    
    # Embedded exercise summary for detail responses
    exercise = fields.Nested(ExerciseSchema, only=('id', 'name', 'category'), dump_only=True)


class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True)
    # Schema Validation 4: Range check on workout length
    duration_minutes = fields.Int(required=True, validate=validate.Range(min=1, max=1440))
    notes = fields.Str(allow_none=True)
    
    # Included when serialized in detailed endpoints
    workout_exercises = fields.List(fields.Nested(WorkoutExerciseSchema), dump_only=True)


class ExerciseDetailSchema(ExerciseSchema):
    # Includes workouts through the relationship
    workouts = fields.List(fields.Nested(WorkoutSchema, only=('id', 'date', 'duration_minutes')), dump_only=True)