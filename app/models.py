# models.py: defines the data models of this application

from datetime import datetime
from flask_login import UserMixin
from app import db, login_manager

# User model
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(60), nullable=False)

# Load user session - retrieves a user object based on the user ID stored in the session.
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Post model
class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    image_file = db.Column(db.String(20), nullable=True, default='default.jpg')  # New field for the image
    author = db.Column(db.String(100), nullable=False)  # New field for 'written by'
    category = db.Column(db.String(100), nullable=False)  # New field for blog category
    date_posted = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_date = db.Column(db.DateTime, nullable=True)

    def __repr__(self):
        return f"Post('{self.title}', '{self.date_posted}', '{self.category}', '{self.author}')"