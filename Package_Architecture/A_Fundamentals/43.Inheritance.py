#Inheritance
'''
The process of 1 class acquiring the properties of another class
-> the class which shares the properties -> parent or super or base class
-> the class which acquiring the properties -> child or sub or derived class
-> inheritance can be referred to as 'IS-A-Relationship'
-> in python we can inherite, variables and functions

Syntax:

class Superclass:
        Implementation Block

class Subclassname(Superclassname): #subclass inherits superclass
        Implementation Block

Advantages->
1)Code Reusability-> reuses code of parent class instead of rewriting in child class
2)logical class hierachy-> code will be in structured and heireachical manner
3)Extensibity-> child class can override the methods of parent class to give new
                functionality

Types of inhertance

1)Single level
2)Multi level
3)Heirarchical level
4)Multiple level
5)Hybrid inheritance

1)Single level: combination of 1 superclass and 1 subclass

2)Multilevel->combination of 2 or more singlevel inheritances

3)heirarchical level: 1 superclass have two or more subclasses

4)multiple level: 1 subclass having the two or more superclass
                ->the attributes and behaviour of multiple superclass can be accessed by the subclass

Note: if both the superclass have same attribute name or method name, based upon the mro(method resolution order)
    the method present in the immediate superclass will be executed

MRO-> Method resolution Order
-> it is a method order in which python Searches classes to find that method
-> this is releveant only when there is more than 1 iheritance path
-> ClassName.mro()

5)Hybrid inheritance
-> combination of different inheritance types
'''

class first:
    def __init__(self):
        print("parent class")

class second:
    def __init__(self):
        print("first child class")

class third(first, second):
    def __init__(self):
        super().__init__()
        print("second child class")


s1 = third()
    

























