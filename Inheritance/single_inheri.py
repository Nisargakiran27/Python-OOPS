# Goal: Practice basic inheritance and method calling.

# Task:
# Create a parent class Vehicle with attributes brand and model and a method start().
# Create a child class Car that inherits from Vehicle and adds a method display_info() to print brand and model.
# Hint: Use super().__init__() to call the parent constructor.

class Vechicle:
    def __init__(self , brand , model):
        self.brand = brand 
        self.model = model

    def start(self):
        print("The Vehical is starting ")

class car(Vechicle):
    def __init__(self, brand , model , color):
        super().__init__(brand , model)
        self.color = color
        
    def display_info(self):
            print(f"the brand name is {self.brand} and its model is {self.model} and car color is {self.color}")


vehi = car ("Kia" , 24,"Black")
vehi.start()
print(vehi.display_info())  # here when yu use print it return None it does not return anything so it gives none