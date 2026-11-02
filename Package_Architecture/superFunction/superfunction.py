class Employee:
    def work(self):
        print("Every employee works for 8 hours")

class Developer(Employee):
    def work(self):
        super().work() #->inbuilt function that helps to call parent class methods
        print("developer works on developing apis")
        #changing the method implementation

d=Developer()
d.work()