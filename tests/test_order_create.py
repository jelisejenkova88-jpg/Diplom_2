import allure
from api_methods.methods import Methods
from data import Data


class TestCreateOrder:

    def test_create_order_authorized(self, authorized_user_token):
        payload = Data.ingredient_id
        response = Methods.create_order(payload=payload, token=authorized_user_token)

        assert response.status_code == 200
        data = response.json()
        assert data.get("success") is True
        assert "name" in data
        assert "order" in data

    def test_create_order_with_ingredients(self, authorized_user_token):
        payload = Data.ingredient_id
        response = Methods.create_order(payload=payload, token=authorized_user_token)
        assert response.status_code == 200
       
    def test_create_order_unauthorized(self):
        payload = Data.ingredient_id
        response = Methods.create_order(payload=payload, token=None)
        assert response.status_code == 401

    def test_create_order_without_ingredients(self, authorized_user_token):
        payload = Data.ingredient_no_id
        response = Methods.create_order(payload=payload, token=authorized_user_token)
        assert response.status_code == 400
        data = response.json()
        assert data.get("success") is False
        assert data.get ("message") == "Ingredient ids must be provided"

    def test_create_order_with_invalid_ingredient_id(self, authorized_user_token):
        payload = Data.ingredient_wrong_id
        response = Methods.create_order(payload=payload, token=authorized_user_token)
        assert response.status_code == 500
