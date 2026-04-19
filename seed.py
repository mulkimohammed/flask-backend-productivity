from app import app
from models import db, User, Task
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()
bcrypt.init_app(app)  # <-- ADD THIS LINE

with app.app_context():
    print("Deleting old data...")
    Task.query.delete()
    User.query.delete()

    print("Creating a test user...")
    hashed_password = bcrypt.generate_password_hash('password123').decode('utf-8')
    test_user = User(username='mulki_student', password_hash=hashed_password)
    
    db.session.add(test_user)
    db.session.commit()

    print("Creating some sample tasks...")
    task1 = Task(
        title="Finish Flask Lab", 
        description="Submit the backend to GitHub", 
        user_id=test_user.id
    )
    task2 = Task(
        title="Review SQL Joins", 
        description="Practice for the next quiz", 
        user_id=test_user.id
    )
    
    db.session.add_all([task1, task2])
    db.session.commit()
    print("Database seeded successfully!")