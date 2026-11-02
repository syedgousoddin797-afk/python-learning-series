#OPERATOR OVERLOADING
'''
->ability to change the behaviour of an object(+,-,*,etc)
for userdefined class by defining special dunder methods

->in Inbuilt class(int,float,list, etc), these are already
overriden and gets invoked when we perform operator functions

->but incase of userdefined(custom(classes, we will have to
define our own logic becoz python looks for those special
methods in Custom class
--------------
1)Arithetic operators
->they work by calling the dunder methods
->these are usaully written values
->becoz in object class,these dunder are not defined

2)relational operators
->they work by calling the dunder methods
->these return Boolean values
->becoz in object class, these dunder are not defined
'''


class Calculate:

    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value

Num1 = Calculate(10)
Num2 = Calculate(20)

print(Num1 + Num2)
