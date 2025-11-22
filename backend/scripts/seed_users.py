"""
Script to seed test users into the database
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app.core.database import SessionLocal
from app.models.user import User
from app.core.security import get_password_hash
import bcrypt

def seed_users():
    db = SessionLocal()
    
    test_users = [
        {
            "email": "seeker@test.com",
            "phone": "1234567890",
            "password": "test123",
            "name": "Test Seeker",
            "role": "seeker",
            "languages_spoken": ["en", "hi"]
        },
        {
            "email": "helper@test.com",
            "phone": "1234567891",
            "password": "test123",
            "name": "Test Helper",
            "role": "helper",
            "languages_spoken": ["en", "hi", "te"]
        },
        {
            "email": "both@test.com",
            "phone": "1234567892",
            "password": "test123",
            "name": "Test Both",
            "role": "both",
            "languages_spoken": ["en"]
        }
    ]
    
    try:
        for user_data in test_users:
            existing = db.query(User).filter(
                (User.email == user_data["email"]) | (User.phone == user_data["phone"])
            ).first()
            if not existing:
                # Hash password directly using bcrypt
                password_bytes = user_data["password"].encode('utf-8')
                password_hash = bcrypt.hashpw(password_bytes, bcrypt.gensalt()).decode('utf-8')
                
                user = User(
                    email=user_data["email"],
                    phone=user_data["phone"],
                    password_hash=password_hash,
                    name=user_data["name"],
                    role=user_data["role"],
                    languages_spoken=user_data["languages_spoken"]
                )
                db.add(user)
                print(f"Created user: {user_data['email']} ({user_data['role']})")
            else:
                print(f"User already exists: {user_data['email']}")
        
        db.commit()
        print("\n[SUCCESS] Test users created successfully!")
        print("\n[LOGIN CREDENTIALS]")
        print("=" * 50)
        for user_data in test_users:
            print(f"\nEmail: {user_data['email']}")
            print(f"Password: {user_data['password']}")
            print(f"Role: {user_data['role']}")
            print(f"Languages: {', '.join(user_data['languages_spoken'])}")
        print("\n" + "=" * 50)
    except Exception as e:
        db.rollback()
        print(f"Error seeding users: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    seed_users()

