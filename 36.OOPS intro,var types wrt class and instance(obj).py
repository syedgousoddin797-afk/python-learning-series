#OOPS
'''
-> In python, we can write program without class, but real time large scale project
oops in needed

-> based on 2 concepts and 4 principle
1)class
2)object/instance

#4 principles
===================
1)Encapsulation       #reference means -> variable
2)inheritance
3)ploymorphism
4)Abstraction

------------------------------------------------------------
Object-Oreiented
->Representing everything in program in the form of objects that store data(states) and
perform actions(behaviours)
->Python treates almost everything as an object(numbers,str,list,function etc)

class-> clas is a Blueprint/template, that describes the property and behaviour of an object
     -> class define states represented using variables
     -> behaviours representes using methods

SYNTAX: class ClassName:
                pass

======================================

Object->Instance of a class
-> it represent real world(student,employee,account) or logical entity
(int,list,str obj) that has state and behaviour
->instantiation ->process of creating Instance of a class

Syntax=>instance = ClassName()

=========================================
Memory Allocation wrt Class and Instances

-> when class is defined, class dictionary gets created and inside it variable and methods of
that class stored in the form of key values format


-> when instance is created, instance dictionary gets created and inside it instance data
stored in the form of key and values format, will have a reference to class

-> using same class -> we can create multiple instances and each instance is independent entity

->changes made to 1 instance DOES NOT affect other instances

==========================================================================

variables wirte class context

1)class variables
2)instance variables

#1)class variables
-> variables defined inside a class but outside all methods

SYNTAX:class ClassName:
            variable_name=value

2)outside the class, it can be defined using the classname,
syntax: className.variablename=value
3)only 1 copy of class variables for entire class and it is not tied to any single instance
4)if any value is common for all instances it should be made as class variable
5)how to access a class variable
        ->ClassName.variableName
        ->instanceref.variablename
6)Modification of class variable ->ClassName.variablename=newvalue, it will affect all the instance


#2)instance variables
->declared/defined using Instance reference
SYNTAX: instance_reference.variable.name=value

-> one copy for each instance, created separately for each instance
->if a variable is Unique for each object, only then make it as a instance variable
-> we can ACCESS and MODIFY an instance variable
        accessing=>using instanceRef.variableName
        modifying=>instanceref.variablename=newvalue
->modifying instance variable variables will Affect only that specific instance
'''


















