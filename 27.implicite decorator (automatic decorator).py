# @Decorator

#using @decoratorFunctionName, which is defined immediately above the 'Fucntion Which u want to decorate'

#USES
'''
1)We can extend the functionality without modifying the source code
2)Code reusability
3)Separation of concerns ->Logging,Error handing, Authentication

'''

'''
def say_hello(fun): #2)DECORATOR function take another function as a parameter 

    def wrapper(): #3)Inner Function should have The DECORATOR LOGIC
        print('hello')
        print('i wise you have a wonderful day')
        fun()
        
    return wrapper #4)return the inner function

@say_hello #@decoratorFunctionName
def greet(): #function which need to be decorate
    print('good afternoon')


#greet=say_hello(greet)#manual decoration, the user calls the function and passes another function

greet()
'''
'''
def greeting_decorator(fun): #Decorator Function,which takes another function as input
    def wrapper():          #inner function contains Decorator Logic
        print('Happy New Year Dear Consumer')
        print('We wish you a properous and successful year ahead')
        fun()
    return wrapper

@greeting_decorator #Implicit decorator
def flipkart_greet():   #Function which i want to decorate
    print('thank you for shopping with flipkart')

#filpkart_greet=greeting_decorator(flipkart_greet) #manual decoration
filpkart_greet()

'''
#Example (login)
'''
def login(func):
    def auth():
        username = str(input('Username:'))
        password = str(input('Password:'))

        if username == 'Aman' and password == '1234':
            print('logging successful')
        else:
            print('denied')
        func()
    return auth
        
@login
def requide():
    print('welcome to profile')

requide()
'''

def varity(func):
    def types_road():
        func()
        print("village road")
        print("taluqa road")
        print("district road")
        print("state road")
        print("high ways")
    return types_road


@varity
def transport():
    print("different types of roads")

transport()


























