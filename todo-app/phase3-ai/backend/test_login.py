#!/usr/bin/env python
# test_login.py - Script to test login endpoint

import asyncio
from fastapi.testclient import TestClient
from src.main import app
import uuid

def test_login():
    client = TestClient(app)
    
    # First, register a new user
    unique_email = f"login_test_{uuid.uuid4()}@example.com"
    register_response = client.post(
        "/api/auth/register",
        json={"email": unique_email, "password": "password123"}
    )
    
    print(f"Register Status Code: {register_response.status_code}")
    print(f"Register Response: {register_response.text}")
    
    # Then, try to login with the registered user
    login_response = client.post(
        "/api/auth/login",
        json={"email": unique_email, "password": "password123"}
    )
    
    print(f"Login Status Code: {login_response.status_code}")
    print(f"Login Response: {login_response.text}")
    
    if login_response.status_code == 200:
        print("Login successful!")
    else:
        print("Login failed!")

if __name__ == "__main__":
    test_login()