class Account:
    def __init__(self, name):
        self.name = name
        self.__p = None
        

    @property
    def p(self):
        return self.__p 

    @p.setter
    def p(self, p):
        self.__p = p

class User:
    def __init__(self, name):
        self.name = name

class Account(User):
    def __init__(self, name, user_id):
        super().__init__(name)
        self.user_id = user_id

s = Account("Duong", "MB Bank")
print(s.name, s.user_id)
# Lan SV01