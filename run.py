#Entry point to run the application 
from app import create_app #imports the create_app function - This function sets up and returns the Flask application instance.

app = create_app() #calls the create_app function to create and configure Flask application.

# to debug and start the application 
if __name__ == "__main__":
    app.run(debug=True)