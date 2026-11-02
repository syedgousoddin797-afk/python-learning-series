#parameter-> in function delacrtion
#arguements-> values/variables passed inside the parenthsis during function call
'''
Types of Arguements
1)Positinal/sequenced arguments
2)keyword arguments
3)Variable length arguments
4)Default arguments
-----------------------------------------------------------------------------------------------

1.Positinal/sequenced arguments
Values are passed in the same order as the parameters present in the function declaration.
->Order matters.
->Number of parameters = number of arguments.
-----------------------------------------------------------------------------------------------
2.keyword arguments
Values are passed using USING PARAMETER NAMES during function call.
->Therefor, order does not matter

Note:-
->positional arguments should come before keyword arguments.
->Cannot pass the same argument twice.
-----------------------------------------------------------------------------------------------
3.variable length argument
used in function declaration when you don't know how many arguments
will be passed during function call.

Note:
3.1) *args -> variable positional arguments (used in function declaration)
3.2)**kwargs -> variable keyword arguments

=> It collects extra positional arguments into tuple!!!PACKING inside the function declaration
Rule:
1)*args can be used only once
2)args must come after positional arguments

Note:
=>packing can be seen IN FUNCTION DECLARATION, when *args is passed.
=>Unpacking is seen when we use *iterable / colletion inside the function call.

But while unpacking, it should match the number of parameter. It unpacks into positional
argument values.

'''

#positional argument
'''
def wish(name,blessing):
    print('happy birthday',blessing, name)

wish('sercie', 'god blast you')

def login(username,password):
    print(f'{username},{password}')

login('podric','hoond')
'''

#keyword argument
'''
def wish(name,marks,subjects):#function declaration
    print(f'congratulations {name} on securing {marks }% in {subjects}')

wish(name='jeevan',marks=45,subjects='thermodynamics') #function call

def order_food(custname,dishname,cost,quantity):
    print(f'{custname} has ordered {quantity}-{dishname}, which costs: {cost} each')

order_food(custname='joffary', quantity=3,dishname='biryani',cost='300')
'''


#variable length argument

'''
#packing by using *arguement in function declaration
def collect(a,b,c,d,e,*args): #in the function declaration, use *args
    print(a,b,c,d,e,args)

collect(12,34,43,34,23)#pos argument
collect(d=10,c=20,e=30,b=40,a=50)#keyword argument
collect(10,20,30,40,50,60,70,80,90)#variable positional argument

print('--------------------------------------------------')

#unpacking by passing *collection name during function call
def collect_unpacked(a,b,c,d):
    print(a,b,c,d)

l=[100,200,300,400]
collect_unpacked(*l) # *collection during function call->*[100,200,300,400]

print('------------------------------------------------------------------------')
'''

# **kwargs -> variable keyword arguments
'''
when it collects extra keyword argument in the form dictinary 

-> **kwargs can be used only once
-> **kwargs must come last in function declaration
-> it collects keyword arguments which are NOT matched by any parameters

NOTE:-
-> packing can be seen when we use **kwargs
-> unpacking is seen when we use **dictionary_reference in function CALL
and it should Match the Elements and parameters


**dictionary_reference in function CALL-> unpack dictionary into keyword
IMP_> keys should match the valid parameters name
'''
'''
def display(name,**kwargs): #in function diclaration
    print(name)
    print(kwargs.keys())

display('mama',age=23,salary=3000,company='amazon')
'''

#unpacking seen in function call using **dictionary_variableName
'''
d={'age':23, 'salary':30000, 'company':'ABC'}

def unpack(age,salary,company): #function declaration
    print(age,salary,company)

unpack(**d) #unpacking during function call using **dictionary_variable

a = ['a','d','g','q','b']
print(sorted(a))
'''

#variable length positional argument(SYNTAX for packing and unpacking)
'''
->PACKING
def function_name(*args):
    print(type(args))      #tuple

function_name(v1,v2,v3,v4....)

->UNPACKING
collection_name=[v1,v2,v3]
def function_name(a,b,c):
    print(a,b,c)

function_name(*collection_name)
'''

#PACKING
'''
def function_name(**kwargs):
    print(type(kwargs)) #dict

function_name(k1=v1,k2=v2,k3=v3..)

->UNPACKING
d={k1=v1,k2=v2,k3=v3}
def function_name(k1,k2,k3):
    print(k1,k2,k3)#

function_name(**d)
'''

print('----------------------------------------------------')


#Defualt argument
'''
-> A default argument is a parameter in a function declaration which already has a predefined value/ default value.
->If the function caller does not provide a value for the parameter, the default value will be used
-> But if we pass a value for the parameter, the new value will replace the default
'''
'''
def show(message='peaceful society'):
    print(message)

show()#i won't pass argument, the default value is used 
show('competitive society')#the new value will replace the default value

def bus_ticket(fare=10,stop='majestic'):
    print(fare,stop)

bus_ticket()

'''
