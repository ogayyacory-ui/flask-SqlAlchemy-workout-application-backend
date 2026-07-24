from datetime import date
from app import app
from models import db, Workout, Exercise, WorkoutExercise


# Seed the database with some initial data
with app.app_context():
    print("Clearing the database...")
    # Ensure database tables exist (in case migrations haven't been run)
    db.create_all()
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    print("Seeding the database...")
    # Create some exercises (categories capitalized to match model/schema)
    ex1 = Exercise(name="Pushups", category="Strength", equipment_needed=False)
    ex2 = Exercise(name="Squats", category="Strength", equipment_needed=False)
    ex3 = Exercise(name="Plank", category="Flexibility", equipment_needed=False)
    ex4 = Exercise(name="Running", category="Cardio", equipment_needed=True)
    # Add exercises to the database
    db.session.add_all([ex1, ex2, ex3, ex4])
    db.session.commit()

    # Create some workouts (use correct field names)
    w1 = Workout(date=date(2023, 6, 1), duration_minutes=60, notes="Felt great today!")
    w2 = Workout(date=date(2023, 6, 2), duration_minutes=45, notes="Leg day!")
    w3 = Workout(date=date(2023, 6, 3), duration_minutes=30, notes="Quick cardio session.")
    w4 = Workout(date=date(2023, 6, 4), duration_minutes=50, notes="Core workout.")
    # Add workouts to the database
    db.session.add_all([w1, w2, w3, w4])
    db.session.commit()

    # Create some workout exercises
    we1 = WorkoutExercise(workout_id=w1.id, exercise_id=ex1.id, sets=3, reps=15)
    we2 = WorkoutExercise(workout_id=w1.id, exercise_id=ex2.id, sets=3, reps=12)
    we3 = WorkoutExercise(workout_id=w2.id, exercise_id=ex2.id, sets=4, reps=10)
    we4 = WorkoutExercise(workout_id=w3.id, exercise_id=ex4.id, sets=1, reps=1, duration_seconds=800)
    we5 = WorkoutExercise(workout_id=w4.id, exercise_id=ex3.id, sets=3, reps=1, duration_seconds=1220)
    # Add workout exercises
    db.session.add_all([we1, we2, we3, we4, we5])
    db.session.commit()

print("Database seeded successfully!")