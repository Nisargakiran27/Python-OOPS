# Scenario 2: Family Hierarchy (Multilevel Inheritance)

# Goal: Understand inheritance chain.
# Task:
# Create Grandparent → Parent → Child classes.
# Each should have a method introducing themselves (e.g., “I am the grandparent”).
# Create an object of Child and call all methods to show inheritance working through generations.

class Grandparent:
    def info_pa (self):
        print("I am Grandparent..")

class Parent(Grandparent):
    def info_pa(self):
        print("I am Parent..")

class Child(Parent,Grandparent):
    # def info_pa(self):
        print("I am the kid..")


c = Child()
c.info_pa()
# c.info_pa()
# c.info_pa()

# Task:
# Create these classes:
# Vehicle → base class
# Engine → adds engine type info
# ElectricCar → inherits from both Vehicle and Engine
# Each class should have:
# An __init__() method
# A method show_details() printing info about that class
# Use super() properly so all constructors run in order
# Create an object of ElectricCar and print details.

class Vehicle:
    def __init__(self , brand):
        self.brand = brand

    def display_info(self):
        print(f"the brand name is {self.brand}")

class Engine:
    def __init__(self, power):
        self.power = power

    def display_info(self):
        print(f"the engine is {self.power}")

class Electric_car(Engine,Vehicle):
    def __init__(self,brand , power ,battery):
        super().__init__(brand)
        Engine.__init__(self,power)
        self.battery = battery

    def display_info(self):
        super().display_info()
        print(f"battery is {self.battery}")

EC = Electric_car("BMW",450 , 100)
EC.display_info()
print(Electric_car.__mro__)