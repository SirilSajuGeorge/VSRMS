from flask import Flask
from models import db
from routes import app

# Configuration for the SQLite database connection
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///vehicle_management.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY']= 'thisisasecretkey'

# Initialize the database extension with the application
db.init_app(app)

# Create the database tables if they don't exist
with app.app_context():
    # This creates all tables defined in models.py within the connected database
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
