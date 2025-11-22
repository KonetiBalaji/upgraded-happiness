"""
Initialize the database - create tables and seed initial data
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app.core.database import Base, engine
from app.models import User, PNR, Match, Message, PointsTransaction, Reward
from app.core.security import get_password_hash

def init_database():
    """Create all tables"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created successfully!")

def seed_initial_data():
    """Seed initial rewards and admin user if needed"""
    from app.core.database import SessionLocal
    
    db = SessionLocal()
    
    try:
        # Seed rewards
        rewards = [
            {
                "name": "Small Pen Gift",
                "points_required": 100,
                "reward_type": "physical",
                "description": "A small pen as a token of appreciation",
                "status": "active"
            },
            {
                "name": "$1 Gift Card",
                "points_required": 500,
                "reward_type": "gift_card",
                "description": "$1 digital gift card",
                "status": "active"
            },
            {
                "name": "$5 Amazon Gift Card",
                "points_required": 2500,
                "reward_type": "gift_card",
                "description": "$5 Amazon gift card",
                "status": "active"
            }
        ]
        
        for reward_data in rewards:
            existing = db.query(Reward).filter(Reward.name == reward_data["name"]).first()
            if not existing:
                reward = Reward(**reward_data)
                db.add(reward)
                print(f"✓ Added reward: {reward_data['name']}")
            else:
                print(f"  Reward already exists: {reward_data['name']}")
        
        db.commit()
        print("✓ Initial data seeded successfully!")
        
    except Exception as e:
        db.rollback()
        print(f"✗ Error seeding data: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    print("=" * 50)
    print("FlightBuddy Database Initialization")
    print("=" * 50)
    init_database()
    print()
    seed_initial_data()
    print()
    print("=" * 50)
    print("Database initialization complete!")
    print("=" * 50)

