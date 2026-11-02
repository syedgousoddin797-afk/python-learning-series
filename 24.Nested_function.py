#Nested function:
'''
-> A function which is defined inside another function is called a nested function.

Syntax:
def outer_func_name():
    def inner_func_name():
        pass

    inner_func_name()

outer_func_name()

-> The inner function is only accessible within / inside the outer function implementation, unless it is returned.
-> We use nested functions when one function helps another function, but we don't want it to be used outside.
-> It is like a helper but private inside the main function.


#start
def outer():
    print('body of outer function')
    def inner():
        print('body of inner function')
    inner()

outer()
#end

#start
def calulate_area():
    def rect_area(b):
        print(l * b, "reactangle")

    rect_area(10,20)

calculate_area()
#end

->The inner function can access the outer function varibales.
->A variable becomes an enclosing / nonlocal variable only
  if the nested function uses it.
->If we try to modify th variable of the outer function
inside the inner function, we ger UnBoundLocalError, therefore we use nonlocal keyword.
'''

def counter(): #outer function
    count=0
    def increment(): #inner function
        #let us update the count(enclosing varaible)
        nonlocal count
        count+=1
        print(count)
    increment()#1 invoking the inner function 4 times within the outer functino
    increment()#2
    increment()#3
    increment()#4
    
counter() #invoking the outer functiononce

