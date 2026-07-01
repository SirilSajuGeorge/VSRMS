from app import app
from models import db, Admin
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt(app)

with app.app_context():
    existing_admin = Admin.query.filter_by(email="admin@example.com").first()
    if not existing_admin:
        hashed_password = bcrypt.generate_password_hash("admin123")
        new_admin = Admin(name="System Admin", email="admin@example.com", password=hashed_password)
        db.session.add(new_admin)
        db.session.commit()
        print("Admin user created successfully.")
    else:
        print("Admin user already exists.")
