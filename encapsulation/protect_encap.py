class Student:
    def __init__ (self, name , grade):
        self.name = name 
        self.__grade = grade

    def show(self):
        print(f"{self.name}'s grade is {self.__grade}")

    def get_grade(self):
        return self.__grade
    
    def set_grade(self,new_grade):
        if new_grade in ['A','B','C','D','F']:
            self.__grade = new_grade

        else:
            print("Invalid Grade..") 

stud_1 = Student("Nisarga" , "J")
print(stud_1.name)
print(stud_1.get_grade())

stud_1.set_grade('J')


# without using @property
class Laptop():
    def __init__(self , brand , price):
        self.brand= brand
        self.__price = price

    def get_price(self):
        return self.__price
    
    def set_price(self, new_price):
        if new_price > 0:                      
            self.__price = new_price  

l1 = Laptop("ASUS", 50000)
print(l1.brand)
print(l1.get_price())

new = l1.set_price(60000)
print("after updating : " ,new)

print(l1.get_price())


# with using @property
class Laptop:
    def __init__(self , brand , price):
        self.brand = brand 
        self.__price = price

    @property
    def show(self):
        return self.__price
    
    @show.setter
    def new(self,new_price):
        if new_price > 0 :
            self.__price == new_price
    

l1 = Laptop("Nisarga", 50000)
print(l1.brand)
print(l1.show)
l1.price = 20000
print(l1.price)