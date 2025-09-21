import allure
from data import GetOrderList

class TestOrdersList:

    @allure.title('Проверка списка заказов')
    @allure.description('Получаем все заказы')
    def test_successful_courier_login(self, create_api):
        api = create_api
        # Arrange
        # Act
        response = api.get_orders_list()
        # Assert
        # Проверяем правильный код ответа
        assert response.status_code == GetOrderList.order_res_ok_code, f"Ожидали {GetOrderList.order_res_ok_code}, получили {response.status_code}"
        response_data = response.json()
        assert "orders" in response_data, f"Ожидали наличие orders в ответе, но его нет"
        assert isinstance(response_data["orders"], list), "orders должен быть словарем"