#!/usr/bin/env python
# test_registration.py - Script to test registration endpoint directly

import asyncio
from fastapi.testclient import TestClient
from src.main import app

def test_registration():
    client = TestClient(app)
    
    import uuid
    # Test registration
    unique_email = f"test_{uuid.uuid4()}@example.com"
    response = client.post(
        "/api/auth/register",
        json={"email": unique_email, "password": "password123"}
    )
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
    
    if response.status_code == 201:  # 201 Created is the expected status for successful registration
        print("Registration successful!")
    else:
        print("Registration failed!")

if __name__ == "__main__":
    test_registration()