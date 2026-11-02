#CLOSURE
'''
CLOSURE->
is an inner funciton that remember and can access the variables from its outer function"(enclosing)
even after the outer function has completed its execution.
->this preserved memory is called as closure

or

A closure is an inner function that remembers and can access the variables from its outer(enclosing) function,
even after the outer function has finished executing.

steps Needed to Create a Closure
1)define a nested function
2)outer funciton should have a variable, local to outer function^^.
2)inner function that uses that outer variable.
3)outer function Returns the inner function and this activates the closure.

'''
'''
def outer():
    var=10 #variable in outer function
    print('outer function body')
    def inner():
        print('accessing outer variable within inner function body',var)
    return inner
inf=outer()
inf()
'''

#DECORATOR(higher order function)
'''
DECORATOR->
A decorator in python is a wrapper function that takes another as input, adds extra functionality/behaviour before to it, and returns
the wrapped (enhanced) function assigned back to the original function name-> without changing the original function's code

steps to define a decorator
1)Nested function
2)outer function should take 1 parameter(another function's reference)
3)Decorator Logic should be inside the Inner Function
4)the Outer function should return the inner Function reference
'''
'''
def wrap_gift(fun): #2)outer function should take 1 parameter(another function's as input)# DECORATOR FUNCTION

    def wrapper():  #Inner fucntion

        print('take the wrapping cover')        #3)Decorator Logic should be inside the Inner function
        print('take the label')
        fun() #choose_gift()
        print('gift is ready')
        
    return wrapper #4)the Outer function should return the inner Function refernce

def chosen_gift():#function which i want to  decorate
    print('smiling buddha')

chosen_gift=wrap_gift(chosen_gift) #identity of the function is same, decorators only wrap, they DON'T Replace action
chosen_gift()  #wrapper()


print('-------------------')

def say_hello(fun): #2)DECORATOR function take another function as a parameter 

    def wrapper(): #3)Inner Function should have The DECORATOR LOGIC
        print('hello')
        print('i wise you have a wonderful day')
        fun()
        
    return wrapper #4)return the inner function


def greet():#function which need to be decorate
    print('good afternoon')

greet=say_hello(greet)#manual decoration, the user calls the function and passes another function
greet()
'''

def names(fun):

    def wrapper():
        fun()
        print("this is from wrapper")
        print("aman,abhi,imran,prasad,basid")
        fun()
    return wrapper


def volley():
    print("team name")
    print("players names")

volley = names(volley)
volley()







































