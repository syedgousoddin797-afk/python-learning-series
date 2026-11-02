print(20+3) #(20).__add__(3)
print((20).__add__(3))
print(20-3) #(20).__sub__(3)
print((20).__sub__(3))
print(20*3) #(20).__mul__(3)
print((20).__mul__(3))
print(20%3) #(20).__mod__(3)
print((20).__mod__(3))
print(20/3) #(20).__turediv__(3)
print((20).__truediv__(3))
print(20//3) #(20).__floordiv__(3)
print((20).__floordiv__(3))

#-----------------------------------------------------------------------

class Number():
    def __init__(self,value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value

    def __sub__(self, other):
           return self.value - other.value

    def __mul__(self, other):
            return self.value * other.value

    def __mod__(self, other):
            return self.value % other.value

    def __truediv__(self, other):
            return self.value / other.value

    def __floordiv__(self, other):
            return self.value // other.value

n1=Number(10)
n2=Number(20)

#add operator on custom class Number
print(n1+n2) 
print(Number.__add__(n1,n2))

print(n1-n2) 
print(Number.__sub__(n1,n2))

print(n1*n2) 
print(Number.__mul__(n1,n2))

print(n1%n2) 
print(Number.__mod__(n1,n2))

print(n1/n2) 
print(Number.__truediv__(n1,n2))

print(n1//n2) 
print(Number.__floordiv__(n1,n2))
