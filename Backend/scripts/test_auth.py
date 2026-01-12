#!/usr/bin/env python3
"""
Test User Registration and Login
Run this script to verify signup and login endpoints work properly.
"""
import requests
import time
import json

BASE = 'http://127.0.0.1:8001'

def test_signup_and_login():
    print("=" * 60)
    print("🧪 Testing User Registration & Login")
    print("=" * 60)
    
    # Generate unique email
    email = f"test{int(time.time())}@example.test"
    password = "TestPassword123!"
    display_name = "Test User"
    role = "student"
    
    print(f"\n📝 Step 1: Register New User")
    print(f"   Email: {email}")
    print(f"   Display Name: {display_name}")
    print(f"   Role: {role}")
    
    signup_res = requests.post(f'{BASE}/auth/signup', json={
        'email': email,
        'password': password,
        'display_name': display_name,
        'role': role
    })
    
    print(f"   Status: {signup_res.status_code}")
    if signup_res.status_code != 200:
        print(f"   ❌ FAILED: {signup_res.text}")
        return False
    
    signup_data = signup_res.json()
    token = signup_data.get('access_token')
    print(f"   ✅ SUCCESS!")
    print(f"   Token: {token[:50]}...")
    
    # Test 2: Login
    print(f"\n🔓 Step 2: Login with Registered User")
    print(f"   Email: {email}")
    print(f"   Password: {password}")
    
    login_res = requests.post(f'{BASE}/auth/login', json={
        'email': email,
        'password': password,
        'display_name': '',
        'role': 'student'
    })
    
    print(f"   Status: {login_res.status_code}")
    if login_res.status_code != 200:
        print(f"   ❌ FAILED: {login_res.text}")
        return False
    
    login_data = login_res.json()
    login_token = login_data.get('access_token')
    print(f"   ✅ SUCCESS!")
    print(f"   Token: {login_token[:50]}...")
    
    # Test 3: Get user profile
    print(f"\n👤 Step 3: Get Current User Profile")
    me_res = requests.get(f'{BASE}/auth/me', 
        headers={'Authorization': f'Bearer {login_token}'}
    )
    
    print(f"   Status: {me_res.status_code}")
    if me_res.status_code != 200:
        print(f"   ❌ FAILED: {me_res.text}")
        return False
    
    profile = me_res.json()
    print(f"   ✅ SUCCESS!")
    print(f"   Profile: {json.dumps(profile, indent=2)}")
    
    print("\n" + "=" * 60)
    print("✅ All Tests Passed!")
    print("=" * 60)
    print(f"\n✨ User '{display_name}' registered and logged in successfully!")
    print(f"   Email: {email}")
    print(f"   ID: {profile.get('id')}")
    print(f"   Role: {profile.get('role')}")
    
    return True

if __name__ == '__main__':
    try:
        test_signup_and_login()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n⚠️ Make sure the backend is running:")
        print(f"   python -m uvicorn app.main:app --host 127.0.0.1 --port 8001")
