class Rel():
    def __init__(self,value):
        self.value = value

    def __gt__(self, other):
        return self.value > other.value

    def __lq__(self, other):
        return self.value < other.value

    def __eq__(self, other):
        return self.value == other.value

    def __gt__(self, other):
        return self.value >= other.value

    def __le__(self, other):
        return self.value <= other.value

    def __ne__(self, other):
        return self.value != other.value

r1=Rel(10)
r2=Rel(20)

print(r1 > r2)  #Rel.__gt__(r1,r2) or (re)__gt__(r1,r2)
print(r1 < r2)  #Rel.__lt__(r1,r2)
print(r1 == r2) #Rel.__eq__(r1,r2)
print(r1 >= r2) #Rel.__le__(r1,r2)
print(r1 <= r2) #Rel.__ge__(r1,r2)
print(r1 != r2) #Rel.__ne__(r1,r2)