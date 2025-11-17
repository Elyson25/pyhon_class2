class Bankaccount:
    def __init__(self, owner, balance=0):
        self.name = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance>= amount:
            self.balance -= amount
        else:
            print("Insufficient funds")

    def get_balance(self):
        return self.balance

#object
account = Bankaccount(owner="Eliud", balance=100)
account.deposit(400)
account.withdraw(270)
print(account.get_balance())

