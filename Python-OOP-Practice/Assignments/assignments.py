# ## ### #### ##### ASSIGNMENT ##### #### ### ## #

class MathUtils:
  @staticmethod
  def add(a,b):
    return a+b
result = MathUtils.add(5,6)
print(result)

# ## ### #### ##### ASSIGNMENT ##### #### ### ## #

class Logger:
  def __init__(self):
    print("Object Created")

  def __del__(self):
    print("Object Destroyed")

log = Logger()
del log

# ## ### #### ##### ASSIGNMENT ##### #### ### ## #

class Employee:
  def __init__(self, name, salary, ssn):
    self.name = name
    self._salary = salary
    self.__ssn = ssn
obj = Employee("John", 50000, 123456789)

print(obj.name)
print(obj._salary)

try:
  print(obj.__ssn)
except AttributeError:
  print("Cannot Access Private Error")

# ## ### #### ##### ASSIGNMENT ##### #### ### ## #
class Person:
  def __init__(self, name):
    self.name = name

class Teacher(Person):
  def __init__(self, name, subject):
    super().__init__(name)
    self.subject = subject

obj = Teacher("Sir Hamza", "Maths")
print(f"Teacher Name: {obj.name}")
print(f"Subject: {obj.subject}")

# ## ### #### ##### ASSIGNMENT ##### #### ### ## #

from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

rect = Rectangle(9, 3)
print("Area of rectangle:", rect.area())

# ## ### #### ##### ASSIGNMENT ##### #### ### ## #

class Dog:
  def __init__(self, name, breed):
    self.name = name
    self.breed = breed

  def bark(self):
    print(f"{self.name}, the {self.breed}, is barking loudly!")

dog1 = Dog("Bruno", "German Shepherd")
dog1.bark()

# ## ### #### ##### ASSIGNMENT ##### #### ### ## #

class Book:
  total_books = 0
  @classmethod
  def increment_book_count(cls):
    cls.total_books += 1

Book.increment_book_count()
Book.increment_book_count()
Book.increment_book_count()
Book.increment_book_count()
Book.increment_book_count()

print(Book.total_books)

# ## ### #### ##### ASSIGNMENT ##### #### ### ## #


class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(c):
        return (c * 9/5) + 32


temp_c = 25
temp_f = TemperatureConverter.celsius_to_fahrenheit(temp_c)
print(f"{temp_c}°C = {temp_f}°F")


# ## ### #### ##### ASSIGNMENT ##### #### ### ## #

class Engine:
  def start(self):
    print(f"Engine is starting")

class Car:
  def __init__(self, engine):
    self.engine = Engine()

  def start_engine(self):
    self.engine.start()

car = Car(Engine())
car.start_engine()


# ## ### #### ##### ASSIGNMENT ##### #### ### ## #

class Employee:
  def __init__(self, name):
    self.name = name

class Department:
  def __init__(self, employee):
    self.employee = employee

  def show_employee_details(self):
    print(f"Employee Name: {self.employee.name}")

emp = Employee("Shayan")
dept = Department(emp)
dept.show_employee_details()

# ## ### #### ##### ASSIGNMENT ##### #### ### ## #
def log_function_call(func):
   def wrapper():
          print("Funtion is being called")
          func()
   return wrapper

@log_function_call
def say_hello():
  print("Hello")

say_hello()


# ## ### #### ##### ASSIGNMENT ##### #### ### ## #

class A:
  def show(self):
    print("Hello from A")

class B(A):
  def show(self):
    print("Hello from B")

class C(A):
  def show(self):
    print("Hello from C")

class D(B,C):
  pass

checking_mro = D()
print(checking_mro.show())


# ## ### #### ##### ASSIGNMENT ##### #### ### ## #

class Product:
    def __init__(self, price):
        self._price = price
        self._is_price_deleted = False

    @property
    def price(self):
        if self._is_price_deleted:
            raise AttributeError("⚠️ Price no longer exists.")
        return self._price

    @price.setter
    def price(self, value):
        if value <= 0:
            print("Enter a valid price")
        else:
            self._price = value
            self._is_price_deleted = False

    @price.deleter
    def price(self):
        if not self._is_price_deleted:
            print("Price is deleted")
            del self._price
            self._is_price_deleted = True
        else:
            pass
product = Product(100)
print(product.price)
product.price = 450
print(product.price)

del product.price

try:
    print(product.price)
except AttributeError:
    pass

try:
    print(product.price)
except AttributeError:
    pass

# ## ### #### ##### ASSIGNMENT ##### #### ### ## #
class Multiplier:
    def __init__(self, factor):
        self.factor = factor

    def __call__(self, x):
        return x * self.factor


double = Multiplier(223)

print(double(78))

print(callable(double))
























