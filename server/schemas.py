from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from marshmallow import fields
from models import db, Exercise, Workout, WorkoutExercise


class WorkoutExerciseSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = WorkoutExercise
        include_relationships = True
        load_instance = True


class ExerciseSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Exercise
        include_relationships = True
        load_instance = True

    workout_exercises = fields.Nested(WorkoutExerciseSchema, many=True)


class WorkoutSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Workout
        include_relationships = True
        load_instance = True

    workout_exercises = fields.Nested(WorkoutExerciseSchema, many=True)
    exercises = fields.Nested(ExerciseSchema, many=True)


exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)