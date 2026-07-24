# Workout Tracker API

A small Flask + SQLAlchemy REST API for tracking workouts, exercises, and the association between them.

Features
- CRUD endpoints for `Workouts` and `Exercises`.
- Join table `WorkoutExercise` to record sets/reps/duration for exercises within workouts.
- Marshmallow schemas for validation and serialization.
- SQLAlchemy models with basic validations and constraints.

Getting started

Prerequisites
- Python 3.10+ (3.12 tested)
- pipenv (optional but recommended) or a Python virtual environment

Install dependencies (pipenv)

```bash
cd workout-tracker-api
pipenv install --dev
pipenv shell
```

Or with venv + pip:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Configuration
- The app reads the `DATABASE_URL` environment variable for the database connection. By default it uses a local SQLite file `test.db`.

Run the app

```bash
# From the repository root
pipenv run python3 server/app.py
# or if using venv
python3 server/app.py
```

Seeding the database

To populate the database with example data:

```bash
DATABASE_URL=sqlite:///test.db pipenv run python3 server/seed.py
```

API Endpoints

- `GET /workouts` — list workouts
- `GET /workouts/<id>` — get workout detail
- `POST /workouts` — create workout (JSON: `date`, `duration_minutes`, `notes`)
- `DELETE /workouts/<id>` — delete workout

- `GET /exercises` — list exercises
- `GET /exercises/<id>` — get exercise detail (includes workouts)
- `POST /exercises` — create exercise (JSON: `name`, `category`, `equipment_needed`)
- `DELETE /exercises/<id>` — delete exercise

- `POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` — add an exercise to a workout (JSON: `reps`, `sets`, `duration_seconds`)

Testing
- There are no automated tests included. You can run simple smoke tests with `curl` or Postman.

Development notes
- Models are in `server/models.py` and use SQLAlchemy with constraints and validations.
- Schemas are in `server/schemas.py` and use Marshmallow for input/output validation.
- If you see `no such table` errors, ensure you either run migrations (`flask db upgrade` if configured) or call `db.create_all()` in development before seeding.

Contributing
- Fork, create a feature branch, and open a PR.

License
- MIT
