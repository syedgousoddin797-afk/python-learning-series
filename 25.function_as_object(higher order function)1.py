'''
Function are 1st class objects in python->
therefore we 'can Alias them', 'pass them as an argument' and 'return them' just like intergers or strings
'''
#1)Function Aliasing->Assinging one functions reference to another variable name
                    #(giving another name to existing function)

'''
def greet():
    print('Hello')

greet() #function call

wish=greet#assign the existing function name to a new variable name #function Aliasing

wish() #the same implementation gets called

def square(number):
    print(number**2)

square(10)

print('-----------------------------')
multiply_byitself=square #assign the existing function name to a new variable name #Function Aliasing
multiply_byitself(10)
'''

#2 Passing function as an Argument to another function

def greet(): #defined a function names as greet
    print('Hello')

def welcome(func): #this welcome function takes another function as a parameter is called as higher order function
    #print(func)
  
    print('your are welcome')#you are welcome
    func()#greet()          #hello

welcome(greet)


#example

def operation(fun1,fun2):                 #operation(add)
    print('performing operation')         #add(20,30)
    fun1(20,30)
    fun2(30,20)

def add(n1,n2):
    print('this is addition')
    print(n1+n2)

def sub(n1,n2):
    print('this is substraction')
    print(n1-n2)

operation(add,sub)
























