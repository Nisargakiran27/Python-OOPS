# class Bank:
#     def __init__(self,name,balance):
#         self.name = name 
#         self._balance = balance


#     def deposite(self, amount):
#         self._balance += amount

#     def get_balance(self):
#         return self._balance
    
# class Banks(Bank):
#     def intrest(self,rate):
#         self._balance += self._balance * rate / 100

# user = Banks("Nisarga" , 50000)
# user.deposite(10000)
# user.intrest(4)
# print(user.get_balance())


class Techer:
    def __init__(self,name , subject):
        self.name = name 
        self._subject = subject

    # def __str__(self):
    #     return f"the {self.name} teaches {self._subject}"
    
    def show_subject(self):
        print(f"student is studying {self._subject}")


class student(Techer):
    def show_subject(self):
        print(f"student is studying {self._subject}")
    
stud_1 = student("Nisarga" , "Math")
print(stud_1)
stud_1.show_subject()