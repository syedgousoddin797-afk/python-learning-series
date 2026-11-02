class Student:

    __schoolname = 'ABC' #private class method

    def __init__(self,name,age):
        self.__sname = name #private instance var  name
        self.__sage = age #private instance var age

    def access(self):   #public instance method
        print(self.__sname,self.__sage) #accessing PRIVATE IV Inside the class inside Instance method

    @classmethod
    def show_schoolname(cls): #public class method
        print(cls.__schoolname)#accessing PRIVATE CV Inside the class inside Instance method

#Accessing public memebers?

#IMP => Can be accessed INSIDE the class and But not outside the class


s=Student('tannu',21)
#print(s.__sname,s.__sage) #accessing PRIVATE CV outside the class # NOT ALLOWED
#print(Student.__schoolname) #accessing PRIVATE CV outside the class # NOT ALLOWED

s.access()
Student.show_schoolname()