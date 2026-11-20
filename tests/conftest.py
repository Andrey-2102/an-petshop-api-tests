import requests
import pytest


BASE_URL = 'https://petstore.swagger.rv-school.ru/api/v3'

@pytest.fixture(scope="function")
def create_pet():
    payload = {
        "id": 1,
        "name": "Buddy",
        "status": "available"
    }
    response = requests.post(url=f"{BASE_URL}/pet", json=payload)
    assert response.status_code == 200, "Статус код != 200"
    response_json = response.json()
    return response_json


@pytest.fixture
def create_order():
    payload = {
        "id": 2,
        "petId": 1,
        "quantity": 1,
        "status": "placed",
        "complete": False,
    }
    response = requests.post(url=f"{BASE_URL}/store/order", json=payload)
    assert response.status_code == 200, "Не удалось создать заказ в фикстуре"
    yield response.json()
    # После теста убираем заказ (если тест его уже удалил - сервер просто ответит 404)
    requests.delete(url=f"{BASE_URL}/store/order/{payload['id']}")