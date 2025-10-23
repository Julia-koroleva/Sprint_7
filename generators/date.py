import random
import string

class CreateUser:
    def __init__(self, login=None, password=None, first_name=None):
        self.login = login if login is not None else self._generate_login()
        self.password = password if password is not None else self._generate_password()
        self.first_name = first_name if first_name is not None else self._generate_first_name()
    
    def _generate_login(self):
        return ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    
    def _generate_password(self):
        return ''.join(random.choices(string.ascii_letters + string.digits + "!@#$%^&*", k=12))
    
    def _generate_first_name(self):
        return ''.join(random.choices(string.ascii_letters, k=8)).capitalize()
    
    def get_user_data(self):
        return {
            "login": self.login,
            "password": self.password,
            "firstName": self.first_name
        }
    
    @classmethod
    def create_random_user(cls):
        return cls()