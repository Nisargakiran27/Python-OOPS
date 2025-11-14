# get student info using public 
class StudentInfo:
    def __init__(self,name , age):
        self.name = name 
        self.age = age

    def __str__(self):
        return f"the student name is {self.name} and their age is {self.age}"

name_input = input("enter your name :")
age_input = int(input("enter your age :"))
student_1 = StudentInfo(name_input,age_input)
print(student_1)

# Problem statement:
# Create a class Employee where name and salary are public attributes.
# Take the employee name and salary as input from the user.
# Print a message showing the employee’s name and salary.
# Later, allow updating the salary directly using public access.

class Employee:
    def __init__(self,name , salary):
        self.name = name 
        self.salary = salary

    def __str__(self):
        return f"The employee name is {self.name} and their salary is {self.salary}"
    
    def __call__(self):
        print(f" Employee: {self.name}, Salary: {self.salary}")
    
emp_name = input("enter the name :")
emp_salary = int(input("enter your salary :"))
employee = Employee(emp_name , emp_salary)
employee()

employee.salary += 10000
print("After Increment...")
employee()

# Problem statement:
# Create a BankAccount class with public attributes: account_holder and balance.
# Requirements:
# User can enter the account holder name and initial balance.
# Print the account details.
# Allow deposit and withdrawal by directly accessing the public balance.
# Print updated balance after transactions.

class Bank:
    def __init__(self,name , balance):
        self.name = name 
        self.balance = balance

    def __str__(self):
        return f"The name is {self.name} and the balance is {self.balance}"

    def __call__(self):
        print( f"the name is {self.name} and the balance is {self.balance}")


user_1 = Bank("Nisarga", 50000)
user_1()

deposite = float(input("enter the amount that need to be deposited:"))
user_1.balance  +=  deposite
print("deposite done", user_1)

withdraw = float(input("enter the amount :"))
user_1.balance -= withdraw
print("withdraw done", user_1)

