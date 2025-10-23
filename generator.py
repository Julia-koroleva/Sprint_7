class Urls():
    main_site = "https://qa-scooter.praktikum-services.ru/"
    courier_login = f"{main_site}/api/v1/courier/login"
    courier_create = f"{main_site}/api/v1/courier"
    courier_delete = f"{main_site}/api/v1/courier/"
    courier_get_orders = f"{main_site}/api/v1/courier/"
    make_order = f"{main_site}/api/v1/orders/finish/"
    delete_order = f"{main_site}/api/v1/orders/cancel"
    get_orderlist = f"{main_site}/api/v1/orders"
    getorder_by_track = f"{main_site}/api/v1/orders/track"
    accept_order = f"{main_site}/api/v1/orders/accept/"
    create_order = f"{main_site}/api/v1/orders"

class Data():
        test_data = {
        "set1": {
            'name': 'Юлия',
            'surname': 'Евстигнеева', 
            'address': 'г.Москва, ул.Кремль, д.1',
            'metro': 'Сокольники',
            'phone': '+79999099999',
            'date': '28.10.2025',
            'period': 'двое суток',
            'color': 'black',
            'message': 'Очень жду самокат'
        },
        "set2": {
            'name': 'Евгения',
            'surname': 'Королева',
            'address': 'г.Кострома, ул. Советская, д.2',
            'metro': 'Черкизовская', 
            'phone': '+79283748877',
            'date': '30.10.2025',
            'period': 'пятеро суток',
            'color': 'grey',
            'message': 'Привет'
        }
    }
        
class Answers():
    user_account_created_success = {'ok': True}
    reqest_without_login = {'code':400, 'message': 'Недостаточно данных для создания учетной записи'}
    request_the_same_login = {'code':409, 'message': 'Этот логин уже используется'}
    delete_courier_without_id = {'code':400, 'message':  'Недостаточно данных для удаления курьера'}
    request_with_fake_id = {'code':404, 'message': 'Курьера с таким id нет'}
    get_orders_without_number = {'code':400, 'message':  'Недостаточно данных для поиска'}
    get_orders_fake_number = {'code':404, 'message': 'Курьер не найден'}
