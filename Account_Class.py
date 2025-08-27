class Account:
    def __init__(self, balance, account):
        self.balance = balance
        self.account = account

    def credit(self, amount):
        self.balance += amount
        return self.balance

    def debit(self, amount):
        self.balance -= amount
        return self.balance
    
    def balance(self, amount): 
        return self.balance  
a1 = Account(5000, 123)    
print(a1.credit(500))
print(a1.debit(1000
               ))
print(a1.balance)

        
