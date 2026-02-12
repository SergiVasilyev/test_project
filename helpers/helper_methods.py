##############################################################################
# Copyright(c) 2026 by Serhii Vasilev
#   Contains Confidential Information - All Rights Reserved
#
# *Filename*:  helper_methods.py
# *Product*:   Favqs API
# *Author*:   Serhii Vasilev
#
# *Description*:
#    Contains API helper methods for interacting with Favqs user endpoints.
# 
#    NOTE: All methods operate via HTTP requests using the requests library.
#          API key must be provided through environment variables.
#
##############################################################################

import requests
import logging
import uuid
import os

BASE_URL = "https://favqs.com/api"
API_KEY = os.getenv("API_KEY")
logger = logging.getLogger(__name__)

assertion_stats = {
    "total": 0,
    "passed": 0,
    "failed": 0
}

# ##################################################################
# *Params*:
#    condition - Boolean expression to be validated (Boolean).
#    message - Description of the assertion being verified (String).
# *Returns*:
#    None
# *Prereqs*:
#    Logger must be configured before calling this method.
# *Purpose*:
#    Custom assertion wrapper that logs PASS or FAIL status for each
#    verification step and raises AssertionError if validation fails.
# ##################################################################
def verify(condition, message):
    logger = logging.getLogger()

    assertion_stats["total"] += 1

    if condition:
        assertion_stats["passed"] += 1
        logger.info(f"{message}: PASSED")
    else:
        assertion_stats["failed"] += 1
        logger.error(f"{message}: FAILED")


##################################################################
# *Params*:
#    None
# *Returns*:
#    dict - Dictionary containing login, email and password.
# *Prereqs*:
#    None
# *Purpose*:
#    Generate random user data for registration.
##################################################################
def generate_random_user():
    random_string = uuid.uuid4().hex[:8]
    user = {
        "login": f"testuser{random_string}",
        "email": f"test{random_string}@gmail.com",
        "password": "Password123"
    }

    logger.info(f"Generated random user: {user['login']}")
    return user


##################################################################
# *Params*:
#    user_token - authentication token of the user (String, optional).
# *Returns*:
#    dict - Headers dictionary for API request.
# *Prereqs*:
#    API_KEY must be set in environment variables.
# *Purpose*:
#    Build headers for Favqs API requests.
##################################################################
def get_headers(user_token=None):
    headers = {
        "Authorization": f'Token token="{API_KEY}"',
        "Content-Type": "application/json"
    }

    if user_token:
        headers["User-Token"] = user_token

    return headers


##################################################################
# *Params*:
#    None
# *Returns*:
#    tuple - (response object, generated user data dictionary).
# *Prereqs*:
#    Valid API_KEY must be provided.
# *Purpose*:
#    Create a new user via Favqs API.
##################################################################
def create_user():
    user_data = generate_random_user()
    logger.info(f"Creating user: {user_data['login']}")

    response = requests.post(
        f"{BASE_URL}/users",
        json={"user": user_data},
        headers=get_headers()
    )

    logger.info(f"Create user status: {response.status_code}")
    return response, user_data


##################################################################
# *Params*:
#    login - user login (String).
#    user_token - authentication token of the user (String).
# *Returns*:
#    response - API response object containing user data.
# *Prereqs*:
#    User must exist and user_token must be valid.
# *Purpose*:
#    Retrieve user information by login.
##################################################################
def get_user(login, user_token):
    logger.info(f"Getting user info: {login}")

    response = requests.get(
        f"{BASE_URL}/users/{login}",
        headers=get_headers(user_token)
    )

    logger.info(f"Get user status: {response.status_code}")
    return response


##################################################################
# *Params*:
#    login - current user login (String).
#    user_token - authentication token of the user (String).
#    new_login - new login value (String).
#    new_email - new email value (String).
# *Returns*:
#    response - API response object after update.
# *Prereqs*:
#    User must exist and user_token must be valid.
# *Purpose*:
#    Update user's login and email.
##################################################################
def update_user(login, user_token, new_login, new_email):
    logger.info(f"Updating user: {login} -> {new_login}")

    update_data = {
        "user": {
            "login": new_login,
            "email": new_email
        }
    }

    response = requests.put(
        f"{BASE_URL}/users/{login}",
        json=update_data,
        headers=get_headers(user_token)
    )

    logger.info(f"Update user status: {response.status_code}")
    return response
