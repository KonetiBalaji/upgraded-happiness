"""
Test script to verify API functionality
"""
import sys
import os
import requests
import json

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

BASE_URL = "http://localhost:8000/api/v1"

def test_health():
    """Test health endpoint"""
    print("Testing health endpoint...")
    try:
        response = requests.get("http://localhost:8000/health")
        assert response.status_code == 200
        print("✓ Health check passed")
        return True
    except Exception as e:
        print(f"✗ Health check failed: {e}")
        return False

def test_register():
    """Test user registration"""
    print("\nTesting user registration...")
    try:
        user_data = {
            "email": f"test_{os.urandom(4).hex()}@example.com",
            "phone": f"+1234567890{os.urandom(2).hex()}",
            "password": "testpassword123",
            "name": "Test User",
            "role": "both",
            "languages_spoken": ["English", "Hindi"]
        }
        response = requests.post(f"{BASE_URL}/auth/register", json=user_data)
        if response.status_code == 201:
            print("✓ User registration successful")
            return response.json()
        else:
            print(f"✗ Registration failed: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"✗ Registration test failed: {e}")
        return None

def test_login(email, password):
    """Test user login"""
    print("\nTesting user login...")
    try:
        data = {
            "username": email,
            "password": password
        }
        response = requests.post(
            f"{BASE_URL}/auth/login",
            data=data,
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        if response.status_code == 200:
            token_data = response.json()
            print("✓ Login successful")
            return token_data["access_token"]
        else:
            print(f"✗ Login failed: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"✗ Login test failed: {e}")
        return None

def test_add_pnr(token):
    """Test adding a PNR"""
    print("\nTesting PNR addition...")
    try:
        headers = {"Authorization": f"Bearer {token}"}
        pnr_data = {
            "pnr_number": "ABC123",
            "origin_airport": "BLR",
            "destination_airport": "DXB",
            "departure_date": "2024-12-25",
            "flight_number": "EK543",
            "airline_code": "EK"
        }
        response = requests.post(f"{BASE_URL}/pnrs", json=pnr_data, headers=headers)
        if response.status_code == 201:
            print("✓ PNR added successfully")
            return response.json()
        else:
            print(f"✗ PNR addition failed: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"✗ PNR test failed: {e}")
        return None

def test_get_pnrs(token):
    """Test getting user PNRs"""
    print("\nTesting get PNRs...")
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{BASE_URL}/pnrs", headers=headers)
        if response.status_code == 200:
            pnrs = response.json()
            print(f"✓ Retrieved {len(pnrs)} PNR(s)")
            return True
        else:
            print(f"✗ Get PNRs failed: {response.status_code} - {response.text}")
            return False
    except Exception as e:
        print(f"✗ Get PNRs test failed: {e}")
        return False

def test_get_rewards():
    """Test getting rewards catalog"""
    print("\nTesting rewards catalog...")
    try:
        response = requests.get(f"{BASE_URL}/rewards/catalog")
        if response.status_code == 200:
            rewards = response.json()
            print(f"✓ Retrieved {len(rewards)} reward(s)")
            return True
        else:
            print(f"✗ Get rewards failed: {response.status_code} - {response.text}")
            return False
    except Exception as e:
        print(f"✗ Rewards test failed: {e}")
        return False

def run_tests():
    """Run all tests"""
    print("=" * 50)
    print("FlightBuddy API Test Suite")
    print("=" * 50)
    
    # Test health
    if not test_health():
        print("\n⚠ Backend server is not running. Please start it with: uvicorn app.main:app --reload")
        return
    
    # Test registration
    user_data = test_register()
    if not user_data:
        return
    
    # Test login
    token = test_login(user_data["email"], "testpassword123")
    if not token:
        return
    
    # Test PNR operations
    test_add_pnr(token)
    test_get_pnrs(token)
    
    # Test rewards
    test_get_rewards()
    
    print("\n" + "=" * 50)
    print("Test suite completed!")
    print("=" * 50)

if __name__ == "__main__":
    run_tests()

