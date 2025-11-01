from abc import ABC, abstractmethod

# Abstract class
class Account(ABC):
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    def show_balance(self):
        return f"Account owner: {self.owner}, Current balance: Rs.{self.balance}"

# Concrete class 1
class SavingsAccount(Account):
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return f"Deposited Rs.{amount} in Savings Account"
        return "Invalid deposit amount"

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            return f"Withdrew Rs.{amount} from Savings Account"
        return "Insufficient funds"

# Concrete class 2
class BusinessAccount(Account):
    def deposit(self, amount):
        self.balance += amount + 50  # Bonus for business account
        return f"Deposited Rs.{amount} + bonus Rs.50 in Business Account"

    def withdraw(self, amount):
        if 0 < amount <= self.balance + 10000:  # Overdraft allowed
            self.balance -= amount
            return f"Withdrew Rs.{amount} (with overdraft option)"
        return "Withdrawal limit exceeded"

# Testing
savings = SavingsAccount("Shayan", 2000)
business = BusinessAccount("DevTech", 5000)

print(savings.deposit(500))
print(savings.withdraw(1000))
print(savings.show_balance())

print(business.deposit(3000))
print(business.withdraw(9000))
print(business.show_balance())
