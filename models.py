# models.py

from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
# Initialize SQLAlchemy (don't forget to call db.init_app(app) in the main app file)
db = SQLAlchemy()


class User(db.Model,UserMixin):
    __tablename__ = 'users'  # Specify the table name explicitly
    id = db.Column(db.Integer, primary_key=True)  # Primary key column
    username = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)

    # Establishes a relationship to the Task table
    tasks = db.relationship('Task', backref='user', lazy=True)

class Task(db.Model):
    __tablename__ = 'tasks'  # Specify the table name explicitly
    id = db.Column(db.Integer, primary_key=True)  # Primary key column
    title = db.Column(db.String(50),nullable=False)
    description = db.Column(db.String(200))
    due_date = db.Column(db.DateTime, nullable=True)
    completed = db.Column(db.Boolean, default=False)

    # Foreign key column pointing to the User table
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False,index=True)