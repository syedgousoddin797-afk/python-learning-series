class Employee: #super or parent class 
    hours = 8

class developer(Employee): #sub or child class (IS - A - Relationship)
    skills = 'python'

# e = Employee()
# print(e.hours)

d = developer()
print(d.skills)
print(d.hours)