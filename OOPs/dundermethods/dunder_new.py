class Employee:
    def __new__(cls): #we are giving our own logic #method overriding
        print("im relicationg the creation logic to show how dunder new gets invoked")
        return object.__new__(cls)

    def __init__(self):
        print('inside the constructor')
#whenever an instance is created, below 2 step are internally invoked
# e=Employee.__new__(Employee)#creating and returning an empty instance
# Employee.__init__(e)

e=Employee()#instantiation
print(e)