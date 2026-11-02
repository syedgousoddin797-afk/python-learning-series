class Student:

    def __init__(self,name,marks): #constructor 

        self.name = name
        self.marks = marks

    def change_name(self,newname): #MI, modify the instance variable name
        print("name has been updated")
        self.name = newname

    def change_marks(self,newmarks): #MI, modify the instance variable marks
        print('marks has been updated')
        self.marks = newmarks

    def Display(self): #MI, Accessing instance variables
        print(self.name)
        print(self.marks)

s = Student("aman",23)
s.Display() #method call Accessing instance variable

s.change_name('apex') #modifying instance variable
s.change_marks(98) #modifying instance variable
s.Display() #method call Accessing instance variable