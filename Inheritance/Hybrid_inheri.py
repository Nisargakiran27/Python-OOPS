# Task Description
# Parent Class: Person
# Attribute: name
# Method: show_name()
# Child Classes (Hierarchical Inheritance):
# Student → adds grade and method show_grade()
# Teacher → adds subject and method show_subject()
# Child of Student (Multilevel Inheritance):
# OnlineStudent → adds platform and method show_platform()
# Create objects of all classes and call their methods.


class Person:
    def __init__(self, name):
        self.name = name

    def show_name(self):
        print(f"the name is {self.name}")

class student(Person):
    def __init__(self,name,grade):
        super().__init__(name)
        self.grade = grade

    def show_grade(self):
        print(f"the grade is :{self.grade}")


class teacher(Person):
    def __init__(self, name , subject):
        super().__init__(name)
        self.subject = subject

    def show_subject(self):
        print(f"the subject is {self.subject}")

class Onlinestudent(student):
    def __init__(self ,name , grade , platform ):
        super().__init__(name , grade)
        self.platform = platform

    def show_platform(self):
        print(f"the platform is {self.platform}")

s = student("Nisarga",'A')
t =teacher("Alice","Math")
o = Onlinestudent("Naman","B","Byjuys")

s.show_name()
s.show_grade()

t.show_name()
t.show_subject()

o.show_name()
o.show_platform()