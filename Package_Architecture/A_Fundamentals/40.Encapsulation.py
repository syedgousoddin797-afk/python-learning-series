#ENCAPSULATION
'''
the process of protecting data by making the varible private and controlling their access through public setter and getter methods

or

bulding/wrapping data and methods together and protecting data from outside access

->Direct access IS NOT given to sensitive data, BUT the class control HOW the data is read/modified

Steps to achieve Encapsulation

1)A class should be public non abstract class
2)variables must be private
3)Suppose to have public getter method(to access /read data safely)
4)suppose to have setter method(to update the data with validation)
5)the class should have non parameterised constructor


SYNTAX:

class ClassName:
        def __init__(self):
            self.__var=value

        def set_var(self,new_value):
            self.__var=new_value

        def get_var(self):
            return self.__var


#ADVANTAGES OF ENCAPSULATION

-> protect sensitive data from direct modification
-> readability of program improved
-> modify the private data with validation
-> make the data read only(only getter method)
    the data write only(only setter method)
    both read and write(both setter and getter methods)

SYNTAX:

classs className:
        def __init__(self,value):
            self.__var = value

        @property   #using property decorator
        def var(self):
            return self.__var

        @var.setter   #setter decorator
        def var(self,newvalue):
            self.__var=newvalue

1)Getter MUST come first
2)Setter MUST come after the Getter
becoz python can allow the uset to set something, only if that property is
Already defined(it should understand what will be accessed)
=>Getter defines the property

----------------------------------------

Achieving Encapsulation using @property

1)@property is a decorator, lets a method to behave like an attribute into a "getter"
->instead of calling it normally like a function, we can access it like a normal attribute

2)@<property>.setter
is a decorator defines the setter for the same property
->allows you to assign a value like a variable, but indirectly it calls a method

#ADVANTAGES

1)it gives you attribute access with method control
2)looks like attribute but works like a method
3)requirements change, the code does not break

'''

#TASK 1 --> BACK-ACCOUNT
'''
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposite(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient funds")
            
account = BankAccount(5000) #--> initial amount

account.deposite(2000) #--> adding amount
account.withdraw(1500)  #--> withdrawing amount
print(account.get_balance())
'''

#TASK 2 --> STUDENT MARKS
'''
class Student:

    def __init__(self, marks):
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self, newmarks):
        if newmarks > 0 and newmarks <= 100:
            self.__marks = newmarks
        else:
            print("invalid marks")


student = Student(73)
print(student.get_marks())

student.set_marks(150)
print(student.get_marks())

student.set_marks(85)
print(student.get_marks())
'''

#TASK 3 --> EMPLOYEE SALARY
'''
class Employee:
    def __init__(self, salary):
        self.__salary = salary

    def get_salary(self):
        return self.__salary

    def set_salary(self, newsalary):
        if newsalary > 0:
            self.__salary += newsalary
        else:
            print("invalide salary")

emp = Employee(5000)
emp.set_salary(1000)
emp.set_salary(10)
print(emp.get_salary())
'''

'''
class Student:

    def __init__(self,newname):
        self.__name = newname


    def get_name(self):
        return self.__name 


    def set_name(self,newname):
        self.__name = newname

s = Student("a")

s.set_name('apex')

print(s.get_name())
'''

class Bank:

    def __init__(self,name,balance):
        self.__name = name
        self.__balance = balance

    @property
    def balance(self):
        return self.__name,self.__balance

    @balance.setter
    def balance(self,values):
        new_name, new_balance = values
        self.__name = new_name
        self.__balance = new_balance
        
s = Bank("apex",10000)

print(s.balance)

s.balance = ("aman",20000)

print(s.balance)






















































































































