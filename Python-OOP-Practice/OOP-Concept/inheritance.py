#### SINGLE INHERITANCE ####
class Vehicle:
    def start(self):
        return "Vehicle started."

class Car(Vehicle):
    def drive(self):
        return "Car is moving."

car1 = Car()
print(car1.start())
print(car1.drive())

#### MULTILEVEL INHERITANCE ####
class Vehicle:
    def start(self):
        return "Vehicle started."

class Car(Vehicle):
    def drive(self):
        return "Car is running on road."

class ElectricCar(Car):
    def charge(self):
        return "Car is charging 🔋"

tesla = ElectricCar()
print(tesla.start())
print(tesla.drive())
print(tesla.charge())

#### MULTIPLE INHERITANCE ####
class Car:
    def drive(self):
        return "Car drives smoothly."

class Technology:
    def autopilot(self):
        return "Autopilot activated."

class SmartCar(Car, Technology):
    def info(self):
        return "SmartCar combines car and AI tech."

auto = SmartCar()
print(auto.drive())
print(auto.autopilot())
print(auto.info())

#### HIERARCHICAL INHERITANCE ####
class Bank:
    def welcome(self):
        return "Welcome to XYZ Bank!"

class SavingsAccount(Bank):
    def account_type(self):
        return "This is a Savings Account."

class CurrentAccount(Bank):
    def account_type(self):
        return "This is a Current Account."

s1 = SavingsAccount()
c1 = CurrentAccount()

print(s1.welcome())
print(s1.account_type())
print(c1.account_type())

#### HYBRID INHERITANCE ####
class A:
    def featureA(self):
        return "Feature A"

class B(A):
    def featureB(self):
        return "Feature B"

class C(A):
    def featureC(self):
        return "Feature C"

class D(B, C):
    def featureD(self):
        return "Feature D"

obj = D()
print(obj.featureA())
print(obj.featureB())
print(obj.featureC())
print(obj.featureD())

