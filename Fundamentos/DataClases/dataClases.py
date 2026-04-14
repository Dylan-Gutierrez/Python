from dataclasses import dataclass
from typing import Any

@dataclass
class User:
    username: str
    email: str
    password: Any = 'Valor por default'

    def saludar(self):
        print(f'Hola mundo, te saluda el usuario {self.username}')

class Admin(User):
    pass

'''
class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email
'''

if __name__ == '__main__':

    admin =  Admin('Cody', 'info@facil.com')

    print(admin.username)
    print(admin.email)

    admin.saludar()