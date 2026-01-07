class Account:
    def __init__(self, name):
        self._balance =0     
        self.__number = 1234

    def check_balance(self):
        return self._balance
    
    def set_balance(self,balance):
        set._balance = balance