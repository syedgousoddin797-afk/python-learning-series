class Student:
    def __init__(self,marks):
        self.__marks = marks

    @property
    def mark(self):
        return self.__marks

    @mark.setter
    def markk(self,value):
        if value >= 0:
            self.__marks = value
        else:
            print("marks cannot be negetive")


s = Student(90)

print(s.mark)


s.markk = 100
print(s.mark)

s.markk = -12
