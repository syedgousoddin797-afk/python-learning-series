#METHODs
'''
Any function defined inside a class

Based on how methods work with instances and class,3 types
1)class methods
2)instance methods
3)static methods

1)class methods
->which belongs to the class itself, not to the instance
->this method works on class level data and not on instance
->it receives the class reference as the 1st paraemeter refered to cls
->class method is declared using @classmethod decorator just above the method

syntax:

class ClassName:

        @classmethod
        def method_name(cls,para1,para2..):
            #method body/logic


->A class method can ACCESS and MODIFICATION the class variables
->accessing a class method using ClassName.classmethod
->when an operation is related to a class and not a particular instance we use class

#2)Instance methods
->which belongs to the instance
->this method works on instance specific data
->it receives the current instance reference as the 1st parameter refered to self

class classname:
        def method_name(self,para1,para2...):
            method body/logic

->instance method can Access and MODIFICATION the instance variables
->accessing a instance method usng instanceref.instanceMethodName
->when an operation is particular instance we use instance methods


#3)Static methods

->Do not depend on class or instance
->this method does not operate on class or instance data
->it DOES NOT receive self or cls as the 1st parameter
-> it defined using @staticmethod

SYNTAX:-

        @staticmethod
        def method_name(para1,para2,...):
            method body/logic

->A static method can be called or invoked using className
->it behaves like a normal function, but it is used when logic is related to class(for logical grouping purpose)
->helper class utility method


#Advantage of Methods
1)enforce a logic before changing data
2)Avoids code Duplication
3)Adheres principles of OOPs
4)it allows abstraction






































'''
