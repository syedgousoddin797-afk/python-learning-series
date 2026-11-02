class Pen:

    def __init__(self,brand,cost):

        self.brand = brand
        self.cost = cost

    def __str__(self):
        return f'Pen brand is {self.brand} and cost is {self.cost}'

p1 = Pen("apsara",15)
p2 = Pen("nataraj",10)
p3 = Pen("Doms",20)

print(p1)
print(p2)
print(p3)
print("---------------")
#or
print(str(p1))
print(str(p2))
print(str(p3))
print("---------------")
#or
print(Pen.__str__(p1))