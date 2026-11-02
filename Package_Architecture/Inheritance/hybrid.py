class Employee: #super or parent class 
    hours = 8
    def work(self):
        print("Employee work")

class FrontEndDeveloper(Employee):
    def render(self):
        print('frontend class method is invoked')

class BackEndDeveloper(Employee):
    def develop_api(self):
        print('backend class method is getting invoked')

class FullStackDeveloper(FrontEndDeveloper,BackEndDeveloper):
    def verify_code(self):
        print('verifies and pushes the code to the production server')

fsd = FullStackDeveloper()
print(fsd.hours)
fsd.work()
fsd.render()
fsd.develop_api()
fsd.verify_code()