class Student:
    def __init__(self):
        self.__marks=0 #defining a private variable
        self.__name=None

    #how to access a private variable,use public method
    def get_marks(self):
        return self.__marks

    def get_name(self):         #GETTER method to access the name
            return self.__name

    def set_name(self,newname): #SETTER method to set
            if newname.isalpha():       #validation before assigning a name
                self.__name=newname
            else:
                 print("invalid name")
    #how to set a value/data to a private variable,using public method
    def set_marks(self,newmarks):       #validation logic before initilising
        if newmarks >= 0 and newmarks <= 100:
            self.__marks=newmarks
        else:
            print("invalide marks ->", newmarks)
s=Student()
#print(s.__marks)#direct accessing is NOT ALLOWED

m=s.get_marks()#indirectly Accessing private variable using public getter method
print('the student marks is :',m)
#directly setting the private data is not possible
#indirectly intialising private variable using public setter method
s.set_marks(95)
print('the marks secured is:', s.get_marks())

print(s.get_name())

print(s.set_name("aman"))

print(s.get_name())
