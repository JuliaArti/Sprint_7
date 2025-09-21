from data import CreateOrder
import allure
import pytest

class TestCourierCreation:
    @pytest.mark.parametrize("color", [
        ([]),
        (["BLACK"]),
        (["BLACK", "GREY"]),
        (["GREY"]),
    ])
    @allure.title('Проверка создания курьера')
    @allure.description('Создаем курьера с полными данными')
    def test_create_courier_success(self, generate_order_data, color):
        # Arrange
        api = generate_order_data[0]
        firstName = generate_order_data[1]["firstName"]
        lastName = generate_order_data[1]["lastName"]
        address = generate_order_data[1]["address"]
        metroStation = generate_order_data[1]["metroStation"]
        phone = generate_order_data[1]["phone"]
        rentTime = generate_order_data[1]["rentTime"]
        deliveryDate = generate_order_data[1]["deliveryDate"]
        comment = generate_order_data[1]["comment"]
        # Act
        response = api.create_order(firstName, lastName, address, metroStation, phone, rentTime, deliveryDate, comment, color)
        
        # Assert
        # Проверяем правильный код ответа
        assert response.status_code == CreateOrder.order_res_ok_code, f"Ожидали {CreateOrder.order_res_ok_code}, получили {response.status_code}"
        
        # Проверяем, что успешный запрос возвращает track
        response_data = response.json()
        assert "track" in response_data, f"Ожидали наличие track в ответе, но его нет"