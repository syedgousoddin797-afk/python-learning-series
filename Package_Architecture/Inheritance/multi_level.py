class Employee: #super or parent class 
    hours = 8

    def work(self):
        print("Employee work")

class developer(Employee): #sub or child class (IS - A - Relationship)
    skills = 'python'

    def develop(self):
        print("developer involved in development")

class frontEndDev(developer):
    role = 'UX desingner'

    def reder(self):
        print("render the web component of website")

e = Employee()
print(e.hours)
e.work()
print('--------------------')

d = developer()
print(d.hours,d.skills)
d.develop()
d.work()
print('--------------------')

f = frontEndDev()
print(f.hours,f.skills,f.skills)
f.reder()
f.work()
f.develop()