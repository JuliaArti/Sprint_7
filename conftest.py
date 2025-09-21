import generators
import pytest
from src.courier_api import CourierAPI

API = CourierAPI()

@pytest.fixture
def create_courier():
    login = generators.login_generator()
    password = generators.password_generator()
    name = generators.first_name_generator()
    create_courier_body = {'login': login, 'password': password, 'first_name': name}
    login_courier_body = {'login': login, 'password': password}
    API.create_courier(login, password, name)
    login_courier = API.login_courier(login, password)
    yield [API, create_courier_body, login_courier_body, login, password]
    API.delete_courier(login_courier.json()["id"])

@pytest.fixture
def generate_courier_data():
    login = generators.login_generator()
    password = generators.password_generator()
    name = generators.first_name_generator()
    create_courier_body = {'login': login, 'password': password, 'first_name': name}
    login_courier_body = {'login': login, 'password': password}
    yield [API, create_courier_body, login_courier_body]
    login_courier = API.login_courier(login, password)
    if (login_courier.status_code == 200):
        API.delete_courier(login_courier.json()["id"])

@pytest.fixture
def generate_order_data():
    firstName = generators.first_name_generator()
    lastName = generators.last_name_generator()
    address = generators.address_generator()
    metroStation = generators.metro_id_generator()
    phone = generators.phone_generator()
    rentTime = generators.rent_time_generator()
    deliveryDate = generators.delivery_date_generator()
    comment = generators.comment_generator()

    create_order_body = {
        'firstName': firstName,
        'lastName': lastName,
        'address': address,
        'metroStation': metroStation,
        'phone': phone,
        'rentTime': rentTime,
        'deliveryDate': deliveryDate,
        'comment': comment
    }
    yield [API, create_order_body]

@pytest.fixture
def create_api():
    return API