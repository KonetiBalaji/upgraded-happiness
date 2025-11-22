"""
Verify that the setup is correct
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

def check_imports():
    """Check if all required modules can be imported"""
    print("Checking imports...")
    try:
        from app.core.config import settings
        from app.core.database import Base, engine
        from app.models import User, PNR, Match, Message, PointsTransaction, Reward
        from app.services.matching_service import MatchingService
        from app.services.translation_service import TranslationService
        from app.services.sms_service import SMSService
        print("✓ All imports successful")
        return True
    except Exception as e:
        print(f"✗ Import error: {e}")
        return False

def check_database():
    """Check database connection"""
    print("\nChecking database connection...")
    try:
        from app.core.database import engine
        from app.core.config import settings
        
        print(f"   Database URL: {settings.DATABASE_URL.split('@')[-1] if '@' in settings.DATABASE_URL else 'SQLite'}")
        
        # Try to connect
        with engine.connect() as conn:
            print("✓ Database connection successful")
        return True
    except Exception as e:
        print(f"✗ Database connection failed: {e}")
        return False

def check_models():
    """Check if models are properly defined"""
    print("\nChecking models...")
    try:
        from app.models import User, PNR, Match, Message, PointsTransaction, Reward
        
        models = [User, PNR, Match, Message, PointsTransaction, Reward]
        for model in models:
            assert hasattr(model, '__tablename__')
        
        print(f"✓ All {len(models)} models are properly defined")
        return True
    except Exception as e:
        print(f"✗ Model check failed: {e}")
        return False

def check_services():
    """Check if services are properly configured"""
    print("\nChecking services...")
    try:
        from app.services.matching_service import MatchingService
        from app.services.translation_service import TranslationService
        from app.services.sms_service import SMSService
        from app.services.points_service import PointsService
        
        print("✓ All services are available")
        return True
    except Exception as e:
        print(f"✗ Service check failed: {e}")
        return False

def main():
    """Run all checks"""
    print("=" * 50)
    print("FlightBuddy Setup Verification")
    print("=" * 50)
    
    checks = [
        check_imports(),
        check_database(),
        check_models(),
        check_services()
    ]
    
    print("\n" + "=" * 50)
    if all(checks):
        print("✓ All checks passed! Setup is correct.")
        print("\nNext steps:")
        print("1. Run: python scripts/init_db.py (to create database)")
        print("2. Run: python run.py (to start server)")
        print("3. Run: python scripts/test_api.py (to test API)")
    else:
        print("✗ Some checks failed. Please review the errors above.")
    print("=" * 50)

if __name__ == "__main__":
    main()

