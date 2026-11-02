#constructor or initialiser or (dunder method)
'''
1)it is special dunder method used to initialise the instance variable of an instance

NOTE:dunder mehtod->special inbuilt methods, that gets automatically called by python
    performing some operations

2)in python, since it is used for initialization, its called as INITIALISER, but we called it as
  constructor because only when an instance gets created,it run automatically

3)SYNTAX:

class ClassName:
    def __init__(self, para1, para2..):
        #Initialization logic

Note: self=>a reference to the current instance
      para=>no of values passed during instance creation inside the parenthesis
    
Note:
1)__init__(self) is not mandatory
2)inside a class
3)self should be 1st parameter and using self, we store/access the data inside the object
4)Instance variables are usually created using constructor
'''
print('-------------------------------------------------')
# before--> convensional way 
''' 
class Employee:
    pass

emp1=Employee() #instantation
emp1.eid=22         #defining IV using instance ref
emp1.pfno=12343
emp1.empname='shankar'
print(emp1.eid,emp1.pfno,emp1.empname) #accessingIV
'''
#after--> initializer or construnctor

class Employee:
    def __init__(self,id,pf,name):
        self.eid=id
        self.pfno=pf
        self.empname=name

emp1 = Employee(1,2123,"Gousuddin")
print(emp1.eid,emp1.pfno,emp1.empname) #accessingIV
'''
internal working of this line like
emp1=Employee.__new__(Employee)
Employee.__init__(emp1,1,2123,"Gousuddin")
'''
emp2 = Employee(2,1123,"Tago")
print(emp2.eid,emp2.pfno,emp2.empname) #accessingIV

emp3 = Employee(3,4523,"Denearcys")
print(emp3.eid,emp3.pfno,emp3.empname) #accessingIV

emp4 = Employee(1,2123,"sansa")
print(emp4.eid,emp4.pfno,emp4.empname) #accessingIV




