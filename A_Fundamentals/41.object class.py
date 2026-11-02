#Object class
'''
->in python every class automatically INHERITS from a bulitin class called as object class
->it provides useful default methods(DUNDER Methods)
->object class is the Root Base class of All python classes and becoz of this even empty
class get behaviours like printing,comparision etc

IMP dunder methods

1)__new__
2)__init__
3)__str__
4)__repr__
5)__eq__

1)__new__(cls)
->it creates and returns a new empty instance/object
->it controles object creation
->it uses object.__new__ to allocate the memory location for the instance

2)__init__(self)
-> it initialises instance variables/attributes
->by default it does NOTHING unless we override it
->use to set the instance variables

3)__str__
->it controls what print(object) shows in the console
->By default str will print an ugly memory address
->for user friendly output
->it is also called as pretty print

def __str__(self):
    return userfrinedly output

4)__repr__(self)

-> ths method retuns umambigous (not confusing) string representation of an object
->official string used for debugging
->default behaviour exactly the same as str
->when will this method gets called
            1)When u invoke repr(reference)
            2)when u print containers(collection of objects)

5)__eq__(self,obj2)

-> it defines how object1 == object2 works
-> By defalut it compares Identity (address), but Not values
-> But in order to compare the values, we need to OVERRIDE it

NOTE: __eq__ is 'overriden' for the INBUILT types(int,float,list)etc
     -> hence for our custom classes, we need to override it If we want to compare the objects by value

When will __eq__ get called/invoked?
->whenver we obj1 == obj2
->this mehtod should always return boolean such as (true or false)

6)__hash__() -> returns a unique interger(hash value of an objct used in set and dictionary
            -> defalut behaviour is return a unique interger for each object

->this gets invoked when we call hash(object)

-----------------------------------------------------------------------------

1)isinstance(object,ClassName):
-> this function checks whether the given object belongs to a praticular class or not
->it returns Boolean (True or False)

'''
#----------------------------------------------------------------------
#__init__ and __new__
class Student:

    def __init__(self):
        print("__init__ called")
        self.name = "Aman"
    
    def __new__(cls):
        print("__new__ called")
        obj = super().__new__(cls)
        return obj


s = Student()

#__str__
class Student2:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}"

s = Student2("Aman", 22)

print(s)

#__repr__

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"Student(name={self.name!r}, age={self.age!r})"


s = Student("Aman", 22)

print(repr(s))


#__eq__
#class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __eq__(self, other):
        return self.name == other.name and self.age == other.age


s1 = Student("Aman", 22)
s2 = Student("Aman", 22)
s3 = Student("Rahul", 23)

print(s1 == s2)
print(s1 == s3)

#__hash__
class Student:

    def __init__(self, roll_no):
        self.roll_no = roll_no

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented

        return self.roll_no == other.roll_no

    def __hash__(self):
        return hash(self.roll_no)


s1 = Student(101)
s2 = Student(101)
s3 = Student(102)

print(hash(s1))
print(hash(s2))

print(s1 == s2)
print(s1 == s3)


