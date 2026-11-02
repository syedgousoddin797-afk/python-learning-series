class Employee:
    def work(self):
        print("Every employee works for 6 hours")

class Developer(Employee):
    def work(self):             #method name and parameter are same
        print("developer works on developing apis")

class Tester(Developer):
    def work(self):             #method name and parameters are same
        print("tester works on testing unit cases")
        #changing the method implementation

d = Developer()
d.work()

t = Tester()
t.work()