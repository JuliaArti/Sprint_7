import random
import allure
from faker import Faker

fake = Faker('ru_RU')

@allure.step('Генерируем новый случайный логин')
def login_generator():
    generated_login  = fake.user_name()
    return generated_login

@allure.step('Генерируем новый случайный пароль')
def password_generator():
    generated_password = fake.random_number(5)
    return generated_password

@allure.step('Генерируем новое случайное имя')
def first_name_generator():
    generate_name = fake.first_name()
    return generate_name

@allure.step('Генерируем новую случайную фамилию')
def last_name_generator():
    generate_name = fake.last_name()
    return generate_name

@allure.step('Генерируем новый случайный адрес')
def address_generator():
    generate_name = fake.address()
    return generate_name

@allure.step('Генерируем новый случайный ID метро')
def metro_id_generator():
    metro_id = random.randint(1, 237)
    return metro_id

@allure.step('Генерируем новый случайный пароль')
def phone_generator():
    phone = fake.numerify(text='+7##########')
    return phone

@allure.step('Генерируем новое случайное ID времяни аренды')
def rent_time_generator():
    rent_time = random.randint(1, 7)
    return rent_time

@allure.step('Генерируем новую случайнуб дату доставки')
def delivery_date_generator():
    delivery_date = fake.future_date()
    return delivery_date.strftime('%Y-%m-%d')

@allure.step('Генерируем новый случайный комментарий')
def comment_generator():
    comment = fake.text()
    return comment