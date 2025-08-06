#!/usr/bin/env python
"""
Simple test script to verify the Gaming Top-Up Management System API.
Run this after starting the Django development server.
"""

import requests
import json

# Base URL for the API
BASE_URL = "http://localhost:8000"

def test_topup_api():
    """Test the topup API endpoint."""
    
    # Test data
    test_data = {
        "gamename": "PUBG Mobile",
        "game_id": "pubg123",
        "product_name": "UC Pack 500",
        "product_id": 1,
        "product_price": 399,
        "user_email": "test@example.com",
        "payment_status": "pending"
    }
    
    print("Testing Top-Up API...")
    print(f"URL: {BASE_URL}/api/topup/")
    print(f"Data: {json.dumps(test_data, indent=2)}")
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/topup/",
            json=test_data,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"\nStatus Code: {response.status_code}")
        
        if response.status_code == 201:
            print("✅ API test successful!")
            print("Response:")
            print(json.dumps(response.json(), indent=2))
        else:
            print("❌ API test failed!")
            print("Response:")
            print(response.text)
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection failed! Make sure the Django server is running on localhost:8000")
    except Exception as e:
        print(f"❌ Error: {e}")

def test_dashboard():
    """Test the dashboard endpoint."""
    print(f"\nTesting Dashboard...")
    print(f"URL: {BASE_URL}/dashboard/")
    
    try:
        response = requests.get(f"{BASE_URL}/dashboard/")
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 302:
            print("✅ Dashboard redirects to login (expected for protected view)")
        elif response.status_code == 200:
            print("✅ Dashboard accessible (user logged in)")
        else:
            print(f"❌ Dashboard test failed with status {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection failed! Make sure the Django server is running on localhost:8000")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    print("🎮 Gaming Top-Up Management System - API Test")
    print("=" * 50)
    
    test_topup_api()
    test_dashboard()
    
    print("\n" + "=" * 50)
    print("Test completed!")
    print("\nTo run the full system:")
    print("1. Start the server: python manage.py runserver")
    print("2. Access admin: http://localhost:8000/admin/")
    print("3. Access dashboard: http://localhost:8000/dashboard/")
    print("4. Test API: Use the test data above with curl or Postman") 