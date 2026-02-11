######################################################################
# Copyright(c) 2026 by Serhii Vasilev
# Contains Confidential Information - All Rights Reserved
#
# *Filename*:   test_users.py
# *Product*:    Favqs API
# *Author(s)*:  Serhii Vasilev
#
# *Description*:
#   This test suite verifies user management functionality
#   via Favqs public API.
#
#   The suite covers:
#     - User creation
#     - Retrieving user information
#     - Updating user login and email
#
# *Approach*:
#   1. Generate random user data.
#   2. Create a new user via API.
#   3. Verify that user login and email match expected values.
#   4. Update user login and email.
#   5. Verify that updated values are correctly returned by API.
#
######################################################################

import pytest
import logging
from helpers.helper_methods import (
    create_user,
    get_user,
    update_user,
    verify
)

logger = logging.getLogger(__name__)

@pytest.fixture

# Creates a new user before each test and returns user data with token.
def created_user():
    response, user_data = create_user()

    verify(response.status_code == 200, "Status code is 200")

    response_json = response.json()
    assert "User-Token" in response_json

    return {
        "login": user_data["login"],
        "email": user_data["email"],
        "user_token": response_json["User-Token"]
    }


# Test-1 Verifies that created user can be retrieved and data matches expected values.
def test_create_and_get_user(created_user):
    logger.info("Starting test_create_and_get_user")

    response = get_user(
        login=created_user["login"],
        user_token=created_user["user_token"]
    )

    verify(response.status_code == 200, "Status code is 200")


    data = response.json()

    verify(data["login"] == created_user["login"], "Login matches")
    verify(data["email"] == created_user["email"], "Email matches")


# Test-2 Verifies that user login and email can be successfully updated.
def test_update_user(created_user):
    logger.info("Starting test_update_user")

    new_login = created_user["login"] + "_updated"
    new_email = "updated_" + created_user["email"]

    response = update_user(
        login=created_user["login"],
        user_token=created_user["user_token"],
        new_login=new_login,
        new_email=new_email
    )

    verify(response.status_code == 200, "Status code is 200")


    data = response.json()

    verify(data["login"] == new_login, "Updated login matches")
    verify(data["email"] == new_email, "Updated email matches")
