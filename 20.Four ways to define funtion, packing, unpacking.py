'''
Working of function:

when a function is created, its implementation is stored in a method area / function
area in memory, and a reference to this implementation is assigned to a variable which is named
after the function name, which is stored in a memory location called stack area / main space.

A function should have a body; if we still need an empty function, we need to use the pass
keyword in the function body

How to access:

If we try access a function without (), it will be treated as a normal varibale
which is pointing that function object.

Therefore, to call a function / invoke a function / execute a function, use the
function name followed by () with appropriate arguments.
'''


#4 ways to define a user defined function
'''
1)without parameters and without return
2)with parameters and without return
3)without parameter and with return
4)with parameter and with return
'''
#1.define userdefined function without parameters and without return
'''
def display():       #function declaration
    print('message')

display()             #function call

print('------------------------------------------------------')

def display():
    num = int(input('enter your name:'))
    if num%2 != 1:
        print("this is an even number")
    else:
        print("this is an odd number")

display()
'''
#2.define userdefined function with parameters and without return
'''
def wish(name1, name2 ):     #function declaration-> 2 parameter
    print(f'{name1}, & {name2}, happy sunday') #parameters can be used in function

wish('Denearys', 'Arrya') #function call -> 2 argument
'''

#2.define userdefined function without parameters and with return

'''
def get_number():
    print('function executed')
    return 123                    #using return keyword
    print('end')                  #won't be executed
    print('last line of function')#won't be executed

#num=get_number()#if function is returning, assign ti to variable
#print(num)

print(get_number())


def get_version():
    return 'motorola3.1'

v1=get_version()
print(v1)
'''


#2.define userdefined function with parameters and with return
'''
def send_otp(number):
    print('otp sent successfully')
    return 8234

otp = send_otp(792239343)
print(otp)
#print(send_otp(1236546466))

def add(num1, num2):
    return num1+num2

res=add(20,30)
print(res)
'''

#PACKING
'''
packing-> Grouping / assigning multiple values into a single variable

1)Manual packing-> user decides which collection type and manually uses
brackets to pack the values
-> [10, 20], (45,55),{89,54}


2)Implicit packing

User does not decide explicitly the collection type.

python automatically collects multiple values into a TUPLE when no container is
specified (brackets)


l=[10,20,30]#manual packing
t=(10,20,30)#manual packing
s={10,20,30}#manual packing

#implicit packing/automatic

a=10,20,30,3.3,'ajay',True
print(a,type(a))
'''

#UNPACKING:
'''
Extracting the values from a sequence (list, tuple, set dict,str)
and assigning them to individual variables.

Note:-

1)The number of variables should match the number of values u r trying to unpack
in the sequence.
'''
'''
l=[10,20,30] #list of 3 values
t=(10,20,30)
sEt={1,2,3}
s='RCB'
string={1:10,2:20,3:30}

n1,n2,n3 = l #unpacking a list into 3 variables
print(type(n1))
print(n1,n2,n3)
'''

#Extended iterable unpacking
'''
When we do not know how many values to unpack.
-> Use *variableName, where the variableName will collected the remaining
values into a list.

Notes:
1)Only one * variable is allowed in unpacking assignment.

2)*variable can be at the beginning, middle, or end.

3)The * variable always stores value in a list

'''

l=[10,20,30,40,50,60,70,2,3.3,6,57,4.7]

a,*b,c=l

print(a+c,b)



































































































