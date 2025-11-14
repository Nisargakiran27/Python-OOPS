# Task Description:
# Create a parent class Person with:
# Attribute: name
# Method: show_name()
# Create two child classes:
# Student → adds grade
# Teacher → adds subject
# Create objects for both and call their methods.

class Person:
    def __init__(self,name):
        self.name = name 

    def show_name(self):
        print(f"the name is {self.name}")


class Student(Person):
    def __init__(self,name ,grade):
        super().__init__(name)
        self.grade = grade 

    def show_details(self):
        print(f"i am the {self.name} and my garde is {self.grade}")


class Teacher(Person):
    def __init__(self,name, subject):
        super().__init__(name)
        self.subject = subject

    def show_details(self):
        print(f"the subject is {self.subject}")



s = Student("Nisarga" , 11)
t = Teacher("Nish","Math")

s.show_name()
s.show_details()

t.show_name()
t.show_details()

# Task Description:
# Parent Class: Appliance
# Attribute: brand
# Method: show_brand() → prints the brand name
# Child Classes:
# WashingMachine → adds capacity attribute and wash() method
# Refrigerator → adds volume attribute and cool() method
# Microwave → adds power attribute and heat() method
# Create objects of each child class and call:
# show_brand() (inherited from parent)
# Their own unique methods

class Parent:
    def __init__(self, brand):
        self.brand = brand

    def show_brand(self):
        print(f"the brand name is: {self.brand} ")

class WashingMachine(Parent):
    def __init__(self , brand , wash):
        super().__init__(brand)
        self.wash = wash

    def show(self):
        print(f"the washing machine washes {self.wash}")

class Microwave(Parent):
    def __init__(self, brand ,heat):
        super().__init__(brand)
        self.heat = heat

    def show(self):
        print(f"the microwave heats at {self.heat}")


w = WashingMachine("IFB", 7)
M = Microwave("LG",15)

w.show_brand()
w.show()

M.show_brand()
M.show()


