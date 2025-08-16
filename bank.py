class BankAccount:
    def __init__(self, account_holder, account_number, balance=0):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New Balance: {self.balance}")
        else:
            print("Deposit amount must be positive!")
    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount}. New Balance: {self.balance}")
        else:
            print("Invalid withdrawal! Check amount or balance.")
    def show_balance(self):
        print(f"Current Balance: {self.balance}")
account1 = BankAccount("Amisha Adhikari", "123456789", 1000)
account1.show_balance()   
account1.deposit(500)     
account1.withdraw(300)     
account1.show_balance()    
