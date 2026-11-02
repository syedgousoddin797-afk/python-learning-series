class Student:

    school_name = 'ABC' #public class method

    def __init__(self,name,age):
        self.sname = name #public instance var  name
        self.sage = age #public instance var age

    def access(self):   #public instance method
        print(self.sname,self.sage) #accessing public IV Inside the class inside Instance method

    @classmethod
    def show_schoolname(cls): #public class method
        print(cls.show_schoolname)#accessing public CV Inside the class inside Instance method

#Accessing public memebers?

#IMP => Can be accessed INSIDE the class and outside the class

print(Student.school_name) #accessing public CV outside the class

s=Student('tannu',21)
print(s.sname,s.sage) #accessing public CV outside the class