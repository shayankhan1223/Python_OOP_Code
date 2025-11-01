#### ENCAPSULATION ####
  ## Basic Example ## 

# class Bank():
#   def __init__(self, name, PIN):
#     self.name = name
#     self.__PIN = PIN
#   def show_PIN(self, password):
#     self.password = password
# pin = Bank("shayan",234)
# print(pin.name)
# print(pin.show_PIN(123))

 ## Advance Example ## 

class Bank:
    def __init__(self, name, account_number, PIN, password, balance=0):
        self.name = name                     
        self.account_number = account_number 
        self.__PIN = PIN                     
        self.__password = password           
        self.__balance = balance             
    
    def check_balance(self, password):
        if password == self.__password:
            return f"Your balance is Rs.{self.__balance}"
        else:
            return "❌ Incorrect password. Access denied."
    
    def show_PIN(self, password):
        if password == self.__password:
            return f"Your PIN is {self.__PIN}"
        else:
            return "⚠️ Wrong password. Can't show PIN."
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"✅ Rs.{amount} deposited successfully."
        return "Deposit amount must be greater than zero."

    def withdraw(self, amount, password):
        if password != self.__password:
            return "❌ Wrong password. Transaction failed."
        if amount > self.__balance:
            return "⚠️ Insufficient balance."
        self.__balance -= amount
        return f"💸 Rs.{amount} withdrawn successfully."


# Example use
user1 = Bank("Shayan", "PK-102233", 76202, "shy123", 5000)

print(user1.name)
print(user1.account_number)
print(user1.show_PIN("shy123"))        
print(user1.check_balance("shy123"))     
print(user1.deposit(3000))               
print(user1.withdraw(3000, "shy123"))    
print(user1.check_balance("shy123"))     
