'''
Function are 1st class objects in python ->
therefore we 'can Alias them', 'pass them as an argument' and 'return them' just like intergers or strings
'''
#1)Function Aliasing->Assinging one functions refernce to another variable name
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

#2)Passing function as an Argument to another function

#2imp predefined higher order function are -> map() and filter()


'''
def greet(): #defined a function names as greet
    print('Hello')

def welcome(func): #this welcome function takes another function as a parameter is called as higher order function
    #print(func)
  
    print('you are welcome')#you are welcome
    func()#greet()          #hello

welcome(greet)
'''

#example-> higher order function
'''
def add(n1,n2):
    print(n1+n2)
add(69,69)
print('--------------------')
def operation(fun,a,b):        #operation(add)
    fun(20,30)                 #add(20,30)
    print('performing operation')

operation(add,30,40)
'''
'''
def square(a):
    print(f'square is={a*a}')

def cube(sq,b):
    rel = b*b*b
    print(f'cube is = {rel}')
    sq(rel)

cube(square,3)
'''

#3)A function returning another function
'''
def outer():
    print('outer function body')
    def inner():
        print('inner function body')
    #inner()
    return inner #outer function is returning the inner functionname

inn=outer() #inn == inner
inn()       #inn() == inner()
'''
'''
def display():              #outer function
    print('displaying')
    def choose_colour():    #inner function
        print('chose colour is red')
    return choose_colour        #outer function return the inner function name

show=display()
show()          #choose_colour()
'''


def my_1st_love():
    name1="Ammi"
    name2="Pappa"
    def access():
        print(f'my life is {name1} and {name2}')
    return access

chup = my_1st_love()
chup()


    






    


