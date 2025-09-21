import allure
from data import CreateCourier

class TestCourierCreation:
    @allure.title('Проверка создания курьера')
    @allure.description('Создаем курьера с полными данными')
    def test_create_courier_success(self, generate_courier_data):
        # Arrange
        api = generate_courier_data[0]
        login = generate_courier_data[1]["login"]
        password = generate_courier_data[1]["password"]
        first_name = generate_courier_data[1]["first_name"]
        # Act
        response = api.create_courier(login, password, first_name)
        
        # Assert
        # Проверяем правильный код ответа
        assert response.status_code == CreateCourier.courier_res_ok_code, f"Ожидали {CreateCourier.courier_res_ok_code}, получили {response.status_code}"
        
        # Проверяем, что успешный запрос возвращает {"ok":true}
        response_data = response.json()
        assert response_data == CreateCourier.courier_res_body_ok, f"Ожидали успешный ответ, получили {response_data}"
    
    @allure.title('Проверка создания курьера (дубликат)')
    @allure.description('Нельзя создать двух одинаковых курьеров')
    def test_create_duplicate_courier(self, generate_courier_data):
        # Arrange
        api = generate_courier_data[0]
        login = generate_courier_data[1]["login"]
        password = generate_courier_data[1]["password"]
        first_name = generate_courier_data[1]["first_name"]
        
        # Создаем первого курьера
        response1 = api.create_courier(login, password, first_name)
        assert response1.status_code == CreateCourier.courier_res_ok_code, "Первый курьер должен регистрироваться без ошибки"
        
        # Act
        # Пытаемся создать второго курьера с таким же логином
        response2 = api.create_courier(login, password, first_name)
        
        # Assert
        # Проверяем, что возвращается ошибка при дубликате логина
        assert response2.status_code == CreateCourier.courier_res_body_already_exists['code'], f"Ожидали {CreateCourier.courier_res_body_already_exists['code']} для дубля, получили {response2.status_code}"
        
        # Проверяем наличие сообщения об ошибке
        response_data = response2.json()
        assert response_data == CreateCourier.courier_res_body_already_exists, f"Ожидали определенный текст ответа, получили {response_data}"
    
    @allure.title('Проверка создания курьера (без логина)')
    @allure.description('Нельзя зарегистрировать курьера без логина')
    def test_create_courier_missing_login(self, generate_courier_data):
        # Arrange
        api = generate_courier_data[0]
        password = generate_courier_data[1]["password"]
        first_name = generate_courier_data[1]["first_name"]
        
        # Act
        response = api.create_courier(None, password, first_name)
        
        # Assert
        # Проверяем правильный код ответа для ошибки
        assert response.status_code == CreateCourier.courier_res_body_no_data['code'], f"Ожидали {CreateCourier.courier_res_body_no_data['code']} без логина, получили {response.status_code}"
        
        # Проверяем сообщение об ошибке
        response_data = response.json()
        assert response_data == CreateCourier.courier_res_body_no_data, f"Ожидали определенный текст ответа, получили {response_data}"
    
    @allure.title('Проверка создания курьера (без пароля)')
    @allure.description('Нельзя зарегистрировать курьера без пароля')
    def test_create_courier_missing_password(self, generate_courier_data):
        # Arrange
        api = generate_courier_data[0]
        login = generate_courier_data[1]["login"]
        first_name = generate_courier_data[1]["first_name"]
        
        # Act
        response = api.create_courier(login, None, first_name)
        
        # Assert
        # Проверяем правильный код ответа для ошибки
        assert response.status_code == CreateCourier.courier_res_body_no_data['code'], f"Ожидали {CreateCourier.courier_res_body_no_data['code']} без пароля, получили {response.status_code}"
        
        # Проверяем сообщение об ошибке
        response_data = response.json()
        assert response_data == CreateCourier.courier_res_body_no_data, f"Ожидали определенный текст ответа, получили {response_data}"
    
    @allure.title('Проверка создания курьера (без имени)')
    @allure.description('Можно зарегистрировать курьера без имени')
    def test_create_courier_missing_first_name(self, generate_courier_data):
        """Тест: если нет поля firstName, запрос возвращает ошибку"""
        # Arrange
        api = generate_courier_data[0]
        login = generate_courier_data[1]["login"]
        password = generate_courier_data[1]["password"]
        
        # Act
        response = api.create_courier(login, password)
        
        # Assert
        # Проверяем правильный код ответа для ошибки
        assert response.status_code == CreateCourier.courier_res_ok_code, f"Ожидали {CreateCourier.courier_res_ok_code} без имени, получили {response.status_code}"
        
        # Проверяем сообщение об ошибке
        response_data = response.json()
        assert response_data == CreateCourier.courier_res_body_ok, f"Ожидали успешный ответ, получили {response_data}"
    
    @allure.title('Проверка создания курьера (без всех полей)')
    @allure.description('Нельзя зарегистрировать курьера без всех полей')
    def test_create_courier_all_fields_missing(self, generate_courier_data):
        """Тест: если все поля отсутствуют, запрос возвращает ошибку"""
        # Act
        api = generate_courier_data[0]
        response = api.create_courier()
        
        # Assert
        # Проверяем правильный код ответа для ошибки
        assert response.status_code == CreateCourier.courier_res_body_no_data['code'], f"Ожидали {CreateCourier.courier_res_body_no_data['code']} без всех полей, получили {response.status_code}"
        
        # Проверяем сообщение об ошибке
        response_data = response.json()
        assert response_data == CreateCourier.courier_res_body_no_data, f"Ожидали определенный текст ответа, получили {response_data}"
    
    @allure.title('Проверка создания курьера (проверка структуры)')
    @allure.description('Проверка структуры успешного ответа')
    def test_create_courier_response_structure(self, generate_courier_data):
        # Arrange
        api = generate_courier_data[0]
        login = generate_courier_data[1]["login"]
        password = generate_courier_data[1]["password"]
        first_name = generate_courier_data[1]["first_name"]
        
        # Act
        response = api.create_courier(login, password, first_name)
        
        # Assert
        assert response.status_code == CreateCourier.courier_res_ok_code
        
        # Проверяем точную структуру успешного ответа
        response_data = response.json()
        assert isinstance(response_data, dict), "Ответ должен быть словарем"
        assert len(response_data) == 1, "В ответе должно быть опоределенное количество полей"
        assert "ok" in response_data, "Вответе должно быть поле 'ok'"
        assert response_data["ok"] is True, "Поле 'ok' должно быть True"
