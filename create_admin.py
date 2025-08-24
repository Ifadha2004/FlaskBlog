from app import create_app, db, bcrypt
from app.models import User

app = create_app()

with app.app_context():
    # Create an admin user with bcrypt for password hashing
    hashed_password = bcrypt.generate_password_hash('adminpassword').decode('utf-8')
    admin_user = User(username='ifi', email='ifi@example.com', password=hashed_password)
    db.session.add(admin_user)
    db.session.commit()
    print("Admin user created!")
