"""
Test PNR matching algorithm
"""
import sys
import os
from datetime import date, time

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app.core.database import SessionLocal
from app.models.user import User
from app.models.pnr import PNR
from app.core.security import get_password_hash
from app.services.matching_service import MatchingService

def create_test_users(db):
    """Create test users"""
    # Seeker user
    seeker = User(
        email="seeker@test.com",
        phone="+1111111111",
        password_hash=get_password_hash("password"),
        name="Seeker User",
        role="seeker",
        languages_spoken=["Telugu", "English"]
    )
    db.add(seeker)
    
    # Helper user
    helper = User(
        email="helper@test.com",
        phone="+2222222222",
        password_hash=get_password_hash("password"),
        name="Helper User",
        role="helper",
        languages_spoken=["Telugu", "English", "Hindi"]
    )
    db.add(helper)
    
    db.commit()
    db.refresh(seeker)
    db.refresh(helper)
    
    return seeker, helper

def create_test_pnrs(db, seeker, helper):
    """Create test PNRs"""
    # Seeker's journey: BLR -> DXB -> LAX -> PHX
    seeker_pnr1 = PNR(
        user_id=seeker.id,
        pnr_number="SEEKER1",
        origin_airport="BLR",
        destination_airport="DXB",
        departure_date=date(2024, 12, 25),
        departure_time=time(10, 0),
        flight_number="EK543",
        airline_code="EK"
    )
    
    seeker_pnr2 = PNR(
        user_id=seeker.id,
        pnr_number="SEEKER2",
        origin_airport="DXB",
        destination_airport="LAX",
        departure_date=date(2024, 12, 26),
        departure_time=time(2, 0),
        flight_number="EK215",
        airline_code="EK"
    )
    
    seeker_pnr3 = PNR(
        user_id=seeker.id,
        pnr_number="SEEKER3",
        origin_airport="LAX",
        destination_airport="PHX",
        departure_date=date(2024, 12, 26),
        departure_time=time(18, 0),
        flight_number="AA1234",
        airline_code="AA"
    )
    
    # Helper's journey: BLR -> DXB (matches first leg)
    helper_pnr1 = PNR(
        user_id=helper.id,
        pnr_number="HELPER1",
        origin_airport="BLR",
        destination_airport="DXB",
        departure_date=date(2024, 12, 25),
        departure_time=time(10, 0),
        flight_number="EK543",  # Same flight!
        airline_code="EK"
    )
    
    db.add(seeker_pnr1)
    db.add(seeker_pnr2)
    db.add(seeker_pnr3)
    db.add(helper_pnr1)
    db.commit()
    
    db.refresh(seeker_pnr1)
    db.refresh(helper_pnr1)
    
    return seeker_pnr1, helper_pnr1

def test_matching():
    """Test the matching algorithm"""
    print("=" * 50)
    print("PNR Matching Algorithm Test")
    print("=" * 50)
    
    db = SessionLocal()
    
    try:
        # Create test data
        print("\n1. Creating test users...")
        seeker, helper = create_test_users(db)
        print(f"   ✓ Seeker: {seeker.email} (languages: {seeker.languages_spoken})")
        print(f"   ✓ Helper: {helper.email} (languages: {helper.languages_spoken})")
        
        print("\n2. Creating test PNRs...")
        seeker_pnr, helper_pnr = create_test_pnrs(db, seeker, helper)
        print(f"   ✓ Seeker PNR: {seeker_pnr.pnr_number} ({seeker_pnr.origin_airport} -> {seeker_pnr.destination_airport})")
        print(f"   ✓ Helper PNR: {helper_pnr.pnr_number} ({helper_pnr.origin_airport} -> {helper_pnr.destination_airport})")
        
        print("\n3. Testing matching algorithm...")
        matching_service = MatchingService(db)
        matches = matching_service.find_matches(seeker_pnr.id)
        
        if matches:
            print(f"   ✓ Found {len(matches)} match(es)")
            for match in matches:
                print(f"     - Match Score: {match['score']}")
                print(f"     - Match Type: {match['type']}")
                print(f"     - Matched PNR: {match['pnr'].pnr_number}")
        else:
            print("   ✗ No matches found")
        
        print("\n4. Testing language matching...")
        # Check if language matching works
        seeker_langs = set(seeker.languages_spoken or [])
        helper_langs = set(helper.languages_spoken or [])
        common_langs = seeker_langs.intersection(helper_langs)
        
        if common_langs:
            print(f"   ✓ Common languages: {', '.join(common_langs)}")
        else:
            print("   ✗ No common languages")
        
        print("\n" + "=" * 50)
        print("Matching test completed!")
        print("=" * 50)
        
    except Exception as e:
        print(f"\n✗ Test failed: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    test_matching()

