#constructor or initialiser or (dunder method)
'''
1)it is special dunder method used to initialise the instance variable of an instance

NOTE:dunder method->special inbuilt methods, that gets automatically called by python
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

#TWO TYPE OF INITIALISER
'''

1)default constructor
->no parameter other than self
->when we don't want to initialise the custom value

2)parameterised constructor
->takes arguments to initilise the IV
->Inside__init__parenthesis,if total no of parameters is n, the user should pass n-1 of arguments

'''

#Advantages of initializer
'''

1)Automatic initialisation
2)initialisation logic in one place
3)making sure intstance gets required values
































