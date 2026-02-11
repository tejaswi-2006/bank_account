class BankAccont:
    
    def __init__(self,name,balance):
        self.name = name
        self.__balance = balance
    def deposit(self,ammount):
        if ammount >0:
            self.__balance += ammount
            print("deposited:",ammount)
        else:
            print("invalid deposition")
    def withdraw(self,ammount):
        if ammount <= self.__balance:
            self.__balance -= ammount
            print("withdrew:",ammount)
        else:
            print("invalid balance")
    def get_balance(self):
        return self.__balance
#child class
class SavingsAccount(BankAccont):
    def __init__(self, name, balance,interst):
        super().__init__(name, balance)
        self.interst = interst
    def withdraw(self, ammount):
        if ammount >self.get_balance():
            print("insufficent bank balance")
        else:
            super().withdraw(ammount)
            print("withdraw from saving:",ammount)
#creating objects
acc1 = BankAccont("teju",10000)
acc2 = BankAccont("ruthi",49999)
save1 = SavingsAccount("shashi",10000,4)
#operations
acc1.deposit(2000)
acc1.withdraw(300)
print("TEJU Balance:",acc1.get_balance())

acc2.withdraw(300)
print("ruthi Balance:",acc2.get_balance())

save1.withdraw(300)
print("shashi Balance:",save1.get_balance())

