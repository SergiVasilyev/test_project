# Favqs API Test Automation

This project contains automated API tests for the Favqs Public API.

The solution was implemented as a test assignment using:

- Python
- requests
- pytest

All user operations are performed strictly via API.

---

# Project Overview

The project validates user-related functionality of the Favqs API:

1. Creating a new user
2. Retrieving user information
3. Updating user data
4. Verifying correctness of updated fields

The project includes structured logging, execution time tracking, and clean helper abstraction.


# Test Cases
## Test 1 – Create and Get User

Steps:
1. Generate random user credentials
2. Send API request to create a new user
3. Retrieve created user via API
4. Verify:
   - login
   - email

---

## Test 2 – Update User

Steps:
1. Create a new user
2. Update:
   - login
   - email
3. Retrieve updated user
4. Verify updated fields

---

# Environment Configuration
   pip install -r requirements.txt

Before running tests, generate an API Key:

   https://favqs.com/api_keys

Set the API key as an environment variable.
# Windows (PowerShell)

   $env:API_KEY="your_api_key"
