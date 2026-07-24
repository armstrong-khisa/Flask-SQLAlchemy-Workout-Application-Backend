from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates
db = SQLAlchemy()

class Exercise(db.Model):
    __tablename__ = 'exercises'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    category = db.Column(db.String)
    equipment_needed = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f'<Exercise id={self.id} name="{self.name}" category="{self.category}">'

class Workout(db.Model):
    __tablename__ = 'workouts'

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    duration_minutes = db.Column(db.Integer)
    notes = db.Column(db.Text)

    def __repr__(self):
        return f'<Workout id={self.id} date={self.date} duration_minutes={self.duration_minutes}>'

class WorkoutExercise(db.Model):
    __tablename__ = 'workout_exercises'

    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey('workouts.id'), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey('exercises.id'), nullable=False)
    reps = db.Column(db.Integer)
    sets = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)

    # Relationships to enable easy cross-referencing
    workout = db.relationship('Workout', backref=db.backref('workout_exercises', cascade='all, delete-orphan'))
    exercise = db.relationship('Exercise', backref=db.backref('workout_exercises', cascade='all, delete-orphan'))

    def __repr__(self):
        return f'<WorkoutExercise id={self.id} workout_id={self.workout_id} exercise_id={self.exercise_id}>'
