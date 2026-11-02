#Method Overriding
'''
->defining a method in child class with same name and same parameters as in the parent class
->the child method replaces(OVERRIDES) the Parent method during execution

Advantages
1)to specialize/change the behaviour of parent method
2)to support runtime polymorphism

SYNTAX:

class SuperClassName:
        def methodname(self):
            #old implementation

class SubClassName(SuperClassName): #inheritance
        def methodname(self):
            #new implementation
            
Note: inheritance is must to achive method overriding
=====================================================
'''

#super()
'''
->inbuilt function that helps to call parent class methods FROM the child class method
->it helps to ACCESS parent class method so that existing functionality is used even while overriding

SYNTAX:
        super().methodname(args)

NOTE: 2 situations where we can use super()
1)method overriding
2)constructor chaining

Constructor->special method, hence it also can be overriden
-> overriding a constructor in child class will STOP the parent constructor initilisation

NOTE:
1)->super().__init__() is used to restore the parent class initialisation and this is called as constructor chaining
2)parent class constructor gets called automaticcally only when there is no child class constructor
'''
