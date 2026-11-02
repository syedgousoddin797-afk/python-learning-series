class Bike:
    def __init__(self,brand,cost):
        self.brand = brand
        self.cost = cost

    def __repr__(self):
        return f'this is bike {self.brand} and cost is {self.cost}'

b1 = Bike("kamwaski",100000)
b2 = Bike("pulsur", 140000)
b3 = Bike("Apache", 110000)

print(b1)
print(b2)
print(b3)
print('----------------')
#or
print(repr(b1))
print(repr(b2))
print(repr(b3))
#or 
#storing into a list

bike_list = [b1,b2,b3]
print(bike_list)