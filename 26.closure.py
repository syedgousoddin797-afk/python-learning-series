#CLOSURE
'''
CLOSURE->
is an inner funciton that remember and can access the variables from its enclosing function"(outer function)
even after the outer function has completed its execution.
->this preserved memory is called as closure

or

A closure is an jinner function that remembers and can access the variables from its enclosing(outer) function,
even after the outer function has finished executing.

steps Needed to Create a Closure
1)define a nested function
2)outer funciton should have a variable, local to outer function**.
2)inner function that uses that outer variable.
3)outer function Returns the inner function and this activates the closure.

'''

def outer():
    var=10 #variable in outer function
    print('outer function body')
    def inner():
        print('accessing outer variable within inner function body',var)
    return inner
inf=outer()
inf()



#DECORATOR
'''
DECORATOR->
A decorator in python is a wrapper function that takes another as input, adds extra functionality/behaviour before to it, and returns
the wrapped (enhanced) function assigned back to the original function name-> without changing the original function's code

steps to define a decorator
1)Nested function
2)outer function should take 1 parameter
3)Decorator Logic should be inside the Inner Function
4)the Outer function should return the inner Function reference
'''
