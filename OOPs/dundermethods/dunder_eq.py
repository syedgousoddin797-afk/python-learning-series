class Mobile:
    def __init__(self,cost):
        self.cost = cost

        

m1 = Mobile(20000)
m2 = Mobile(20000)

print(id(m1),id(m2))

print(m1==m2)
