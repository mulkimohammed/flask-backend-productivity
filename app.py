from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from sqlalchemy_serializer import SerializerMixin

db = SQLAlchemy()

# ADD THIS (app setup)
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# ADD THIS (initialize db + migrate)
db.init_app(app)
migrate = Migrate(app, db)


class User(db.Model, SerializerMixin):
    __tablename__ = 'users'
    serialize_rules = ('-tasks.user',)

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String, unique=True, nullable=False)
    password_hash = db.Column(db.String, nullable=False)
    tasks = db.relationship('Task', backref='user', lazy=True)


class Task(db.Model, SerializerMixin):
    __tablename__ = 'tasks'
    serialize_rules = ('-user.tasks',)

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String, nullable=False)
    description = db.Column(db.String)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)