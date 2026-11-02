from one_Abstract import Vehicle

class Bike(Vehicle):
    def __init__(self,n):
        super().__init__(n)
    def start(self):
        print("bike start with kick")

class Scooty(Vehicle):
    def __init__(self,n):
            super().__init__(n)
    def start(self):
        print("scooty start with self start")

class Car(Vehicle):
    def __init__(self,n):
            super().__init__(n)
    def start(self):
        print("car start with key")