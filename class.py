# File: class_about.py

''' CLASS
    (1) What is class
    (2) ordinary vs static properties
    (3) special methods
'''

print("===== What is class =====")
# class - blueprint for object creation!
# structure > state constructor method


class Person():
    # state
    message = "static state property"

    # constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # method
    def introduce(self):
        print(f"{self.name} says: How do you do!")

    def say_age(self):
        print(f"{self.name} says I am {self.age}!")

    @classmethod
    def explain(cls):
        print("static method property executed!")


person1 = Person("Justin", 25)
person2 = Person("Martin", 35)
person3 = Person("John", 22)

# ordinary state
print("person1.name:", person1.name)

# ordinary method
person1.introduce()
person2.say_age()

# File: class.about.py

print("===== special/magic methods =====")
# Python's most common special methods are below:
# __init__  __new__  __str__  __call__  __getitem__  __eq__  __len__ ...


class Car():
    # state
    description = "This class makes cars"

    # constructor
    def __new__(cls, *args):
        print("* __new__ *")
        return super().__new__(cls)

    def __init__(self, name, year):
        self.name = name
        self.year = year

    # method
    def start_engine(self):
        print(f"the {self.name} started engine!")

    def stop_engine(self):
        print(f"the {self.name} stopped engine!")

    def __str__(self):
        return f"{self.name} ({self.year})"

    # --- Added examples for the rest of the magic methods in the comment ---
    def __call__(self):
        # Lets you call the object like a function: my_car()
        print(f"Honk! {self.name} was called directly!")

    def __getitem__(self, index):
        # Lets you index the object like a list: my_car[0]
        specs = [self.name, self.year]
        return specs[index]

    def __eq__(self, other):
        # Lets you compare two objects with ==: my_car == your_car
        return self.name == other.name and self.year == other.year

    def __len__(self):
        # Lets you use len() onx the object: len(my_car)
        return len(self.name)


my_car = Car("Ferrari", 2025)
my_car.start_engine()
my_car.stop_engine()

print("------")
your_car = Car("Tayota", 2026)
print(your_car)

my_car()                         # triggers __call__
print("Index 0:", my_car[0])     # triggers __getitem__
print("Equal?:", my_car == your_car)  # triggers __eq__
print("Length:", len(my_car))    # triggers __len__
