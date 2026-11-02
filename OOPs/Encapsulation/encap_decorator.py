class Student:
    def __init__(self):
        self.__name = None
        self.__marks = 0
    @property
    def name(self):
        return self.__name

    @property
    def marks(self):
        return self.__marks

    @name.setter
    def name(self, newname):
        if newname.isalpha():  #validation before assigning a name
            self.__name = newname
        else:
            print("Invalide characters!!")

    @marks.setter
    def marks(self, newmarks):
        if newmarks > 0 and newmarks <= 100: #validation logic before initialising
            self.__marks = newmarks
        else:
            print("invalide marks number entered !!!",newmarks)

s = Student()
#print(s.get_name()) --> conventional way of calling 
print(s.name) #the way we access private varibale , is just like accessing a normal variable

#s.set_name("apex") --> conventional way of assinging or updating value
s.name="Aman" # the way we set private varibale, is just like setting a normal varibale

print(s.name)#the way we access private variable, is just like accessing a normal variable
s.marks= 73 # the way we set private varibale, is just like setting a normal varibale
print(s.marks)