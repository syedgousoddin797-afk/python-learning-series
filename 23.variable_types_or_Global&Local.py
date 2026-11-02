#TYPES OF VARIABLES BASED OF SCOPE:
'''

Global variable

Local variable

1.Global variable:

->1)variable which is declared outside of all functions & classes.
->2)The vaiables which are created in main space / stack
->3)Global variable can be accessed from anywhere in the module(inside or outside the function).
->4)Global variables can be modified outside the function, but to
"modify a global variable inside a function" we need to use the
'GLOBAL' keyword, or else it will throw UnBoundLocalError.
'''
'''
#start
a=10 #Global variable
def show():
    print(a)#Access GV inside fucntion? yes 10
    print('hi')
show()
a=11 #modifying GV outside the function yes
print(a)#access GV outside function 10
#end
'''

'''
a=10 #GV
def display():
    global a
    print('displaying')
    print('accessing GV inside a function',a)
    a=a+5 #modifying GV inside a function #UnboundLocalError
    print('modified GV inside a function',a)

display()
print('accessing GV outside a function',a)
a=20#modifying GV outside the function
print('modified GV is ',a)
'''

'''

2.Local variable:

->Its is a vaiable which is declared inside the function.
->It can be accessed only inside the function.
->Local variable can be modified inside that function only
->Local variable are created inside the local variable scope of the function
and once the function execution is completed, they are destroyed
'''
'''
#start
def display():
    a=10#LV
    print('only inside a function, i can access LV',a)
    a=a+34
    print('modified LV inside function is',a)

display() #function call
#print(a)#CANNOT access LV OUTSIDE the function

#a=a+45 #cannot Modify LV OUTSIDE  a function
print(a)
'''

print('start')
a=100#GV 
def outer():
    b=333 #It becomes Enclosing var/Non local variable only when the Nested function uses/refers to it
    print('body of outer function',a)
    def inner():
        nonlocal b #use nonlocal keyword to modify the outer(enclosing) function within inner function
        c=80#LV
        print('Access Gloabl Variable in innerfunction',a)
        print('Aceess Enclosing Variable/Nonlocal variable in inner function',b)
        b=b+33
        print(b)
        print('access LocalVariable in inner function',c)
    inner()
outer()
print('end')
'''
-> Parameter are local variable of the function
-----------------------------------------------
Note:

-> When both global and local variables have the same name inside the function,
   python uses the local variable first (global variable is shadowed).

When to use global keyword:

-> when you want to modify the global inside a function, the we have to use the global keyword.
->The parameter name and the global variable name should not be, the same when using the global keyword.


print('====================================================================')
'''


















