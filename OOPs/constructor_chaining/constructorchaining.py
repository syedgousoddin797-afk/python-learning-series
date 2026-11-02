class Person(): #parent class
    def __init__(self,name,age): #parent class constructor
        self.name = name
        self.age = age

class Student(Person): #child classes
    def __init__(self,name,age,sid,fees): #child class constructor
        super().__init__(name,age) #super() is used to parent constructor initilaisation
        self.sid=sid
        self.fees=fees

class Employee(Person): #child class
    def __init__(self,name,age,eid,salary):
        super().__init__(name,age) #super() is used to parent constructor initilaisation
        self.eid = eid
        self.salary=salary

s1 = Student('amy',23,1,20000)
e1 = Employee('Ben',45,1992,300000)

print(s1.name,s1.age,s1.fees,s1.sid)
print('-----------------------------')
print(e1.name,e1.age,e1.salary,e1.eid)