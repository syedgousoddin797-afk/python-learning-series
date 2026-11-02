class Mobile:
    def __init__(self,cost,prdno):
        self.prdno=prdno
        self.cost=cost

    def __hash__(self): #overriding the hash
        return self.prdno

m1=Mobile(20000,12)
m2=Mobile(20000,13)

print(hash(m1))
print(hash(m2))

print(m1.__hash__())

    