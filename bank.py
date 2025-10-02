class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    
    def deposit(self):
        print(self.owner + ' | ' + str(self.balance))
        self.balance += 50
        print(f"Jauns atlikums: {self.balance}")

    def took(self, amount):
        print(self.owner + ' | ' + str(self.balance))
        self.balance += amount
        print(f"Jauns atlikums: {self.balance}")
    
    def info(self):
        print(f"{self.owner} konta atlikums: {self.balance}")

account = BankAccount("Anna", 0)
account.deposit()
account.took(50)
account.info()