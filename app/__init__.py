from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
# from app import app, db

# Initialize extensions
db = SQLAlchemy()
bcrypt = Bcrypt()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)
    
    # Set up the configuration for the Flask app - creates a new Flask application
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db' #to specify the databse location
    app.config['SECRET_KEY'] = b"\x1a\x99\xab\x08\x19:\xda\xd2\xb6^\x1fz\xb6\x8d\xc6\xb9\xecB'u\xbcG\xa4\xf3" #Use for session management
    
    # Initialize extensions
    db.init_app(app) #connects the db 
    bcrypt.init_app(app)  # Initialize Bcrypt for - password hashing algorithm
    login_manager.init_app(app)  # Initialize LoginManager for handling user sessions

    # Configure the login view for LoginManager
    login_manager.login_view = 'main.login'  # Set the default login view route
    login_manager.login_message_category = 'info'  # Message category for flash messages related to login.
    
    # Initialize Flask-Migrate for database migrations
    migrate = Migrate(app, db)
    
    # Import and register Blueprints (routes are under `app/routes.py`)
    from app.routes import bp as main_bp #Imports the bp blueprint from the routes module.
    app.register_blueprint(main_bp) #Registers the blueprint with the Flask app - to view the routes
    
    # Avoid circular imports by importing routes at the end
    from app import routes
    
    return app
