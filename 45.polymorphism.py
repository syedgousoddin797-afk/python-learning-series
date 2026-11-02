#polymorphism

'''
Polymorphism is the ability of a method or operator to perform different tasks depending on the type of object it operates on.

'''

#1.DuckTyping

'''
if it quack like a duck and walk like a duck then it is a duck how it sense means
it doesn't matter what is class or how many it, if it have a same function name but different functionality
'''
'''
class Duck:
    def swim(self):
        print("i am duck and i can swim")

    def speak(self):
        print("quack quack!!")

class Dog:
    def swim(self):
        print("i am dog and i can swim")

    def speak(self):
        print("bhau bhau!!")
        
class Display:
    def display(self, dis):
        dis.swim()
        dis.speak()

dis = Display()

duck = Duck()
dis.display(duck)

dog = Dog()
dis.display(dog)
'''

#2.Operator Overloading

'''
Operator overloading is a feature in Python that allows us to define or customize
the behavior of existing operators for user-defined objects using special methods.
'''

#1
class ComplexNumber:
    def __init__(self,r,i):
        self.real = r
        self.imaginary = i

    def __add__(self, other):
        return f"{self.real + other.real} + {self.imaginary + other.imaginary}i"

c1 = ComplexNumber(2,4)
c2 = ComplexNumber(3,6)
print(c1+c2)

#2
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def __gt__(self,other):
        if self.age > other.age:
            return True
        else:
            return False

person1 = Person("muju",7)
person2 = Person("saifan", 6)

if person1 > person2:
    print(f"bill will be paying by the {person1.name}")
else:
    print(f"bill will be paying by the {person2.name}")
    

#3.Method Overloading (compile time polymorphism)

'''
* method overloading is considered as compile time ploymorphism.
* where we creating multiple method with the same name but different number of parameters 
* python does not support the method overloading
'''
'''
class calculate:
    def add(self,a,b):
        print(a+b)

    def add(self,a,b,c):
        print(a+b+c)

cal = calculate()
cal.add(1,2)'''
#it does not work because it overrides the previous method with lastest define method


#4.Method Overriding

'''
* Method overriding can be achived by the inheritance and child class inherit from the parent class the properties of the parent will be
  overriden in child with same method name and calling that function using super() function.
'''

class Father:
    def sleep(self):
        print("father sleep on 11Am")

    def eat(self):
        print("eat at 10pm")

class Son(Father):
    def sleep(self):
        print("son sleep on the 2Am")
    

def display(call):
    call.sleep()
    call.eat()

father = Father()
son = Son()

display(father)
display(son)












































































