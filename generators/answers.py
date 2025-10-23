class Answers():
    user_account_created_success = {'ok': True}
    reqest_without_login = {'code':400, 'message': 'Недостаточно данных для создания учетной записи'}
    request_the_same_login = {'code':409, 'message': 'Этот логин уже используется'}
    delete_courier_without_id = {'code':400, 'message':  'Недостаточно данных для удаления курьера'}
    request_with_fake_id = {'code':404, 'message': 'Курьера с таким id нет'}
    login_with_another_log_pass = {'code':404, 'message': 'Учетная запись не найдена'}
    login_without_nessessary_atributes = {'code':400, 'message': 'Недостаточно данных для входа'}
    get_orders_without_number = {'code':400, 'message':  'Недостаточно данных для поиска'}
    get_orders_fake_number = {'code':404, 'message': 'Курьер не найден'}
