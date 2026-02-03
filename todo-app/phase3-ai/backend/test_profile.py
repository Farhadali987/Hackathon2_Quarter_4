#!/usr/bin/env python
# test_profile.py - Script to test profile endpoint

from fastapi.testclient import TestClient
from src.main import app
import uuid
import json

def test_profile():
    client = TestClient(app)
    
    # First, register a new user
    unique_email = f"profile_test_{uuid.uuid4()}@example.com"
    register_response = client.post(
        "/api/auth/register",
        json={"email": unique_email, "password": "password123"}
    )
    
    print(f"Register Status Code: {register_response.status_code}")
    if register_response.status_code == 201:
        print("Registration successful!")
        
        # Then, try to login with the registered user
        login_response = client.post(
            "/api/auth/login",
            json={"email": unique_email, "password": "password123"}
        )
        
        print(f"Login Status Code: {login_response.status_code}")
        if login_response.status_code == 200:
            print("Login successful!")
            
            # Extract the token from the login response
            token_data = login_response.json()
            access_token = token_data.get("access_token")
            
            # Now test the profile endpoint with the token
            profile_response = client.get(
                "/api/auth/profile",
                headers={"Authorization": f"Bearer {access_token}"}
            )
            
            print(f"Profile Status Code: {profile_response.status_code}")
            print(f"Profile Response: {profile_response.text}")
            
            if profile_response.status_code == 200:
                print("Profile retrieval successful!")
            else:
                print("Profile retrieval failed!")
        else:
            print("Login failed!")
    else:
        print("Registration failed!")

if __name__ == "__main__":
    test_profile()