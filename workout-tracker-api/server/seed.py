from datetime import date
from app import app
from models import db, Workout, Exercise, WorkoutExercise


# Seed the database with some initial data
with app.app_context():
    print("Clearing the database...")
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    print("Seeding the database...")
    # Create some exercises
    ex1 = Exercise(name = "pushups", category = "strength", description = "A bodyweight exercise that targets the chest, shoulders, and triceps.")
    ex2 = Exercise(name = "squats", category = "strength", description = "A compound exercise that targets the quadriceps, glutes, and hamstrings.")
    ex3 = Exercise(name = "plank", category = "core", description = "A static exercise that targets the core muscles.")
    ex4 = Exercise(name = "running", category = "cardio", description = "A cardiovascular exercise that improves endurance and burns calories.")
    # Add exercises to the database
    db.session.add_all([ex1, ex2, ex3, ex4])
    db.session.commit()

    # Create some workouts
    w1 = Workout(date = date(2023, 6, 1), duration = 60, notes = "Felt great today!")
    w2 = Workout(date = date(2023, 6, 2), duration = 45, notes = "Leg day!")
    w3 = Workout(date = date(2023, 6, 3), duration = 30, notes = "Quick cardio session.")
    w4 = Workout(date = date(2023, 6, 4), duration = 50, notes = "Core workout.")
    # Add workouts to the database
    db.session.add_all([w1, w2, w3, w4])
    db.session.commit()

    # Create some workout exercises
    we1 = WorkoutExercise(workout_id = w1.id, exercise_id = ex1.id, sets = 3, reps = 15)
    we2 = WorkoutExercise(workout_id = w1.id, exercise_id = ex2.id, sets = 3, reps = 12)
    we3 = WorkoutExercise(workout_id = w2.id, exercise_id = ex2.id, sets = 4, reps = 10)
    we4 = WorkoutExercise(workout_id = w3.id, exercise_id = ex4.id, sets = 1, reps = 1, duration_seconds = 800)
    we5 = WorkoutExercise(workout_id = w4.id, exercise_id = ex3.id, sets = 3, reps = 1, duration_seconds = 1220)
    # Add workout
    db.session.add_all([we1, we2, we3, we4, we5])
    db.session.commit()     

print("Database seeded successfully!")