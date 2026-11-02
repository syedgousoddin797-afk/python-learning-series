''' this module showcase the usage of the dunder variable in python'''
#dunder variable or method
print(__name__)#'__main__'
print(__file__)#it will execute the path of current executing module
print(__package__)#it is used by import system which tells to which package the module belongs to
print(__cached__)#it stores the full files path of the bytecode cached module generated for that module
print(__doc__)#it stores the doc string of a module,class,function



def add(a,b):
    '''this function perform addition operation'''
    print(a+b)
print(add.__doc__)

if __name__ == '__main__':#invoke the function(testing code), only when it is executed directly
    add(10,20)#testing the code whether code is works



























#day 1---------------------------
'''
#print("this is init module of pack1")

for i in range(5):
    print(i)

def greet():
    print("Never give up")

greet()
'''