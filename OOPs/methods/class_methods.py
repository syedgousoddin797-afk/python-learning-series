'''
1)class methods
->which belongs to the calss itself, not to the instance
->this method works on class level data and not on instance
->it receives the class reference as the 1st paraemeter refered to cls
->class method is declared using @classmethod decorator just above the method

syntax:

class ClassName:

        @classmethod
        def method_name(cls):
            #method body/logic
'''

class Employee:
    company='ABC'   #cv
    leaves=12       #cv

    @classmethod
    def change_structure(cls):#class method is used to access/modify class level data
        print(cls.company) #accessing a cv using class method
        print(cls.leaves)
        cls.leaves=23 #modifiying the class variable using class method

Employee.change_structure()
print(Employee.leaves)