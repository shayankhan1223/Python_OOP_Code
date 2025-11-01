    # ------------- 🔸 META CLASS 🔸 -------------


class MyMeta(type):
    def __new__(cls, name, bases, dct):
        print(f"Class name: {name}")
        print(f"Class bases: {bases}")
        print(f"Class methods: {dct}")
        return super().__new__(cls, name, bases, dct)

class Parent:
    def __init__(self, DNA, height):
        self.DNA = DNA
        self.height = height

class Child(Parent, metaclass=MyMeta):
    def __init__(self, DNA, height, age):
        super().__init__(DNA, height)
        self.age = age
        self.DNA = DNA
        self.height = height

    def show_info(self):
        print(f"DNA: {self.DNA}")
        print(f"Height: {self.height}")
        print(f"Age: {self.age}")

class Info(Child, metaclass=MyMeta):
    def __init__(self, name, address, DNA, height, age):
        super().__init__(DNA, height, age)
        self.name = name
        self.address = address

    def show_info(self):
        print(f"Name: {self.name}")
        print(f"Address: {self.address}")
        print(f"DNA: {self.DNA}")
        print(f"Height: {self.height}")
        print(f"Age: {self.age}")

    def __str__(self):
        return f"\n Name: {self.name}\n \n Address: {self.address}\n \n Age: {self.age}"

# Create object
person = Info("Shayan", "Karachi", "XY123", 5.9, 17)
print(person)
