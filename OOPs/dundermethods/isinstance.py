from dundermethods.dunder_init import Pen

class Mobile:
    def __init__(self,cost,prdno):
        self.prdno=prdno
        self.cost=cost


m1=Mobile(20000,12)
m2=Mobile(20000,13)

print(isinstance(m1,Mobile)) #here we are comparing the whether object matching to same class or not
print(isinstance(m1,Pen))

    