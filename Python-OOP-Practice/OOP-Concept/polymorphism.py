#### Method Overloading Simulation ####

class Calculator:
    def add(self, a=None, b=None, c=None):
        if a is not None and b is not None and c is not None:
            return a + b + c
        elif a is not None and b is not None:
            return a + b
        else:
            return "Please provide at least two numbers"

calc = Calculator()
print(calc.add(2, 3))       
print(calc.add(2, 3, 4))   
print(calc.add(5))          


class Animal:
    def sound(self):
        return "Some generic animal sound"

class Dog(Animal):
    def sound(self):
        return "Bark bark!"

class Cat(Animal):
    def sound(self):
        return "Meow meow!"

animals = [Dog(), Cat(), Animal()]
for a in animals:
    print(a.sound())

    #### Practice ####

class Payment:
    def pay(self, amount):
        return f"Processing payment of Rs.{amount}"

class CreditCard(Payment):
    def pay(self, amount):
        return f"Paid Rs.{amount} using Credit Card 💳"

class PayPal(Payment):
    def pay(self, amount):
        return f"Paid Rs.{amount} using PayPal 💻"

class Crypto(Payment):
    def pay(self, amount):
        return f"Paid Rs.{amount} using Bitcoin ₿"

payments = [CreditCard(), PayPal(), Crypto()]
for method in payments:
    print(method.pay(5000))

