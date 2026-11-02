class FrontEndDeveloper:
    def develop_api(self):
        print('frontend class method is invoked')

class BackEndDeveloper:
    def develop_api(self):
        print('backend class method is getting invoked')

class Tester:
    def develop_api(self):
        print('tester class method is getting invoked')

class FullStackDeveloper(FrontEndDeveloper,BackEndDeveloper,Tester):
    def verify_code(self):
        print('verifies and pushes the code to the production server')


fsd = FullStackDeveloper()
print(FullStackDeveloper.mro())
fsd.develop_api()