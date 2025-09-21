

class Url:
    BASE_URL = 'https://qa-scooter.praktikum-services.ru'
    CREATE_COURIER_ENDPOINT = "/api/v1/courier"
    LOGIN_COURIER_ENDPOINT = "/api/v1/courier/login"
    ORDERS_ENDPOINT = "/api/v1/orders"
    DELETE_COURIER_ENDPOINT = "/api/v1/courier/{id}"
    COURIER_LOGIN = "/api/v1/courier/login"
    COURIER_DELETE = "/api/v1/courier/{}"
    CREATE_ORDER_ENDPOINT = "/api/v1/orders"

class CreateCourier:
    
    courier_res_ok_code = 201

    courier_res_body_ok = {
        "ok": True
    }
    
    courier_res_body_no_data = {
        "code": 400,
        "message":  "Недостаточно данных для создания учетной записи"
    }
        
    courier_res_body_already_exists = {
        "code": 409,
        "message": "Этот логин уже используется. Попробуйте другой."
    }

class LoginCourier:
    
    courier_res_ok_code = 200
    
    courier_res_body_no_data = {
        "code": 400,
        "message":  "Недостаточно данных для входа"
    }
        
    courier_res_body_not_found = {
        "code": 404,
        "message": "Учетная запись не найдена"
    }
    
class CreateOrder:
    order_res_ok_code = 201

class GetOrderList:
    order_res_ok_code = 200

