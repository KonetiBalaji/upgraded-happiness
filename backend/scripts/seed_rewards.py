"""
Script to seed initial rewards into the database
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app.core.database import SessionLocal
from app.models.reward import Reward

def seed_rewards():
    db = SessionLocal()
    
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
    
    try:
        for reward_data in rewards:
            existing = db.query(Reward).filter(Reward.name == reward_data["name"]).first()
            if not existing:
                reward = Reward(**reward_data)
                db.add(reward)
                print(f"Added reward: {reward_data['name']}")
            else:
                print(f"Reward already exists: {reward_data['name']}")
        
        db.commit()
        print("Rewards seeded successfully!")
    except Exception as e:
        db.rollback()
        print(f"Error seeding rewards: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_rewards()

