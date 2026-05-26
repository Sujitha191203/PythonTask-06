# Problem 1: Bank Account 

class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.__balance = balance  

    def deposit(self, amount):
        self.__balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def get_balance(self):
        return self.__balance


class SavingsAccount(BankAccount):
    def __init__(self, account_number, balance, interest_rate):
        super().__init__(account_number, balance)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        interest = self.get_balance() 
        return interest


class CurrentAccount(BankAccount):
    def __init__(self, account_number, balance, minimum_balance):
        super().__init__(account_number, balance)
        self.minimum_balance = minimum_balance

    def withdraw(self, amount):
        if self.get_balance() - amount >= self.minimum_balance:
            super().withdraw(amount)
        else:
            print("Cannot withdraw. Minimum balance required.")


savings = SavingsAccount("SA101", 10000, 5)
savings.deposit(2000)
print("Interest:", savings.calculate_interest())
print("Balance:", savings.get_balance())

current = CurrentAccount("CA101", 15000, 5000)
current.withdraw(7000)
print("Balance:", current.get_balance())