class BankAccount:
    def __init__(self, account_number, owner, balance=0.0):
        self.account_number=account_number
        self.owner=owner
        self.balance=balance
    def deposit(self, amount):
        self.balance+=amount
    def withdraw(self, amount):
        if self.balance<amount:
            print("Mablag' yetarli emas!!!")
        else:
            self.balance-=amount
    def get_balance(self):
        return self.balance
    def __str__(self):
        return f"""Ismi: {self.owner}
Nomeri: {self.account_number}
Joriy balansi: {self.balance}"""
hisob = BankAccount(account_number="12345", owner="Ali Karimov")
hisob.deposit(500000)
hisob.withdraw(200000)
print(hisob)