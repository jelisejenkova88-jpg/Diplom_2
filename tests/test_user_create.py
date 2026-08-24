import pytest
import allure
from api_methods.methods import Methods
from generators import generate_registration_data
from data import Data


class TestUserCreate:
    def test_create_user_structure_and_token_correct(self, create_test_user):
        payload = create_test_user["payload"]
        response = create_test_user["response"]
        data = response.json()

        assert response.status_code == 200
        assert data.get("success") is True
        assert "accessToken" in data
        assert data["accessToken"] is not None
        assert "refreshToken" in data

    def test_create_user_data_match_correct(self, create_test_user):
        payload = create_test_user["payload"]
        response = create_test_user["response"]
        data = response.json()
        user_info = data["user"]
        assert user_info.get("email") == payload["email"]
        assert user_info.get("name") == payload["name"]

    def test_create_user_duplicate_email_error(self):
        email = Data.existing_email
        password = Data.existing_password
        name = Data.existing_name
        response = Methods.create_user(email, password, name)
        data = response.json()
        assert response.status_code == 403
        assert data.get("success") is False
        assert data.get ("message") == "User already exists"

    @pytest.mark.parametrize('field_name', ["email", "password", "name"])
    def test_create_user_missing_field(self, field_name):
        payload = generate_registration_data()
        bad_payload = {"email":payload["email"],
                       "password":payload["password"],
                       "name":payload["name"]
                       }
        bad_payload[field_name] = None
        response = Methods.create_user(**bad_payload)
        data = response.json()
        assert response.status_code == 403
        assert data.get("success") is False
        assert data.get ("message") == "Email, password and name are required fields"
