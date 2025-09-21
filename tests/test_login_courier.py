import allure
from data import LoginCourier

class TestLoginCourier:

    @allure.title('Проверка авторизации курьера')
    @allure.description('Создаем курьера и авторизуемся')
    def test_successful_courier_login(self, create_courier):
        # Arrange
        api = create_courier[0]
        login = create_courier[1]["login"]
        password = create_courier[1]["password"]
        # Act
        response = api.login_courier(login, password)
        # Assert
        # Проверяем правильный код ответа
        assert response.status_code == LoginCourier.courier_res_ok_code, f"Ожидали {LoginCourier.courier_res_ok_code}, получили {response.status_code}"
        response_data = response.json()
        assert "id" in response_data, f"Ожидали наличие id в ответе, но его нет"

    @allure.title('Проверка авторизации без обязательного поля(логин)')
    @allure.description('Авторизация без логина')    
    def test_login_no_login(self, create_courier):
        # Arrange
        api = create_courier[0]
        password = create_courier[1]["password"]
        # Act
        response = api.login_courier(None, password)
        # Assert
        # Проверяем правильный код ответа
        assert response.status_code == LoginCourier.courier_res_body_no_data['code'], f"Ожидали {LoginCourier.courier_res_body_no_data['code']}, получили {response.status_code}"

        response_data = response.json()
        assert response_data == LoginCourier.courier_res_body_no_data, f"Ожидали определенный текст ответа, получили {response_data}"

    @allure.title('Проверка авторизации без обязательного поля(пароль)')    
    @allure.description('Авторизация без пароля') 
    def test_login_no_password(self, create_courier):
        # Arrange
        api = create_courier[0]
        login = create_courier[1]["login"]
        # Act
        response = api.login_courier(login, None)
        # Assert
        # Проверяем правильный код ответа
        assert response.status_code == LoginCourier.courier_res_body_no_data['code'], f"Ожидали {LoginCourier.courier_res_body_no_data['code']}, получили {response.status_code}"

        response_data = response.json()
        assert response_data == LoginCourier.courier_res_body_no_data, f"Ожидали определенный текст ответа, получили {response_data}"

    @allure.title('Проверка авторизации с несуществующей парой логин-пароль(пароль)')
    @allure.description('Авторизация с неверным паролем')    
    def test_wrong_password(self, create_courier):
        # Arrange
        api = create_courier[0]
        login = create_courier[1]["login"]
        password = "987852"
        # Act
        response = api.login_courier(login, password)
        # Assert
        # Проверяем правильный код ответа
        assert response.status_code == LoginCourier.courier_res_body_not_found['code'], f"Ожидали {LoginCourier.courier_res_body_not_found['code']}, получили {response.status_code}"
        response_data = response.json()
        assert response_data == LoginCourier.courier_res_body_not_found, f"Ожидали определенный текст ответа, получили {response_data}"    


    @allure.title('Проверка авторизации с несуществующей парой логин-пароль(логин)')
    @allure.description('Авторизация с неверным логином')    
    def test_wrong_login(self, create_courier):
        # Arrange
        api = create_courier[0]
        login = "babayka"
        password = create_courier[1]["password"]
        # Act
        response = api.login_courier(login, password)
        # Assert
        # Проверяем правильный код ответа
        assert response.status_code == LoginCourier.courier_res_body_not_found['code'], f"Ожидали {LoginCourier.courier_res_body_not_found['code']}, получили {response.status_code}"
        response_data = response.json()
        assert response_data == LoginCourier.courier_res_body_not_found, f"Ожидали определенный текст ответа, получили {response_data}"