import requests
import allure
from data import Url

class CourierAPI:
    @allure.step('Отправляем запрос регистрации курьера')
    def create_courier(self, login=None, password=None, first_name=None):
        url = Url.BASE_URL + Url.CREATE_COURIER_ENDPOINT
        payload = {}
        
        if login is not None:
            payload["login"] = login
        if password is not None:
            payload["password"] = password
        if first_name is not None:
            payload["firstName"] = first_name

        response = requests.post(url, json=payload)
        return response
    
    @allure.step('Отправляем запрос авторизации курьера')
    def login_courier(self, login, password):
        url = Url.BASE_URL + Url.LOGIN_COURIER_ENDPOINT
        payload = {
            "login": login,
            "password": password
        }

        response = requests.post(url, json=payload)
        return response
    
    @allure.step('Отправляем запрос удаления курьера')
    def delete_courier(self, courier_id):
        url = Url.BASE_URL + Url.DELETE_COURIER_ENDPOINT.format(id=courier_id)

        response = requests.delete(url)
        return response

        
    @allure.step('Отправляем запрос создания заказа')
    def create_order(self, firstName=None, lastName=None, address=None, metroStation=None, phone=None, rentTime=None, deliveryDate=None, comment=None, color=None,):
        url = Url.BASE_URL + Url.CREATE_ORDER_ENDPOINT
        payload = {}
        
        if firstName is not None:
            payload["firstName"] = firstName
        if lastName is not None:
            payload["lastName"] = lastName
        if address is not None:
            payload["address"] = address
        if metroStation is not None:
            payload["metroStation"] = metroStation
        if phone is not None:
            payload["phone"] = phone
        if rentTime is not None:
            payload["rentTime"] = rentTime
        if deliveryDate is not None:
            payload["deliveryDate"] = deliveryDate
        if comment is not None:
            payload["comment"] = comment
        if color is not None:
            payload["color"] = color
        response = requests.post(url, json=payload)
        return response
    
    @allure.step('Отправляем запрос получение списка заказов')
    def get_orders_list(self):
        url = Url.BASE_URL + Url.ORDERS_ENDPOINT

        response = requests.get(url)
        return response
