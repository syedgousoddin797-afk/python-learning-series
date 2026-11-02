#LEVEL TWO

#1. Find the second-largest number among three numbers without using max() or sort(). 
'''
l = [ 7,9,8,1,2,4,3,5]
first = 0
second = l[0]
for i in l:
    if i>first:
        first = i
for j in l:
    if j<first and j>second:
        second = j
print(second)
'''

#2. Check whether three given sides form a valid triangle and identify the type of triangle. 
        

#5. Reverse a number using a loop and check whether it is a palindrome. 
'''
num = 112211
st = str(num)
rev = ""
for i in st:
    rev = i + rev
if int(rev) == num:
    print('iSpalindrom')
else:
    print('is not palindrome')
'''

#6. Find the second-largest digit in a number without converting it to a string. 
'''
num =5349341
first = 0
second = 0
third = 0
i=0
while num>0:
    digit = num%10
    if digit > first:
        second = first
        first = digit
    elif digit > second and digit != first:
        third = second
        second = digit
    elif digit > third and digit != second:
        third = second
       
    num = num//10
    i+=1
print(first)
print(second)
print(third)
'''










#LEVEL ONE

#1.QS
'''
nums = [1,2,3,4,5]
double = (list(map(lambda ele:ele*2, nums)))
print(double)

#or

def sq(*nums):
    for i in nums:
        return i*2

print(list(map(sq, nums)))
'''

#2.QS
'''
nums = [10,20,30]
print(list(map(lambda i:str(i),nums)))
#or
string = []

for i in nums:
    newStr = str(i)
    string.append(newStr)

print(string)
'''

#3.QS
'''
nums =['1','2','3','4']
print(list(map(lambda ele:int(ele), nums)))
#or
New_list= []
for i in nums:
    newNums = int(i)
    New_list.append(newNums)
print(New_list)
'''
#4.QS
'''
names = ['aman','rahul','rohit']
print(list(map(lambda name:name.upper(),names))) 
#or
New_names = []
for i in names:
    Cp = i.upper()
    New_names.append(Cp)
print(New_names)
'''

#LEVEL TWO

#5.QS
'''
words=['apple','banana','cat']
print(list(map(lambda ele:len(ele),words)))
#or
word_len=[]
for i in words:
    length = len(i)
    word_len.append(length)
print(word_len)
'''
#6.QS
'''
temps = [0,20,30,40]
print(list(map(lambda f:f*9/5+32, temps)))

#or
fheit=[]
for c in temps:
    f = c * 9/5 + 32
    fheit.append(f)
print(fheit)
'''

''''
#7.QS
names = ['john', 'alice', 'bob']
print(list(map(lambda letter:letter.capitalize(),names)))

#8.QS
words = ['Hi', 'Hello', 'Bye']
print(list(map(lambda word:word+('!'),words)))

#LEVEL THREE

#9.QS
a = [1, 2, 3]
b = [4, 5, 6]
d = [3,4,2]

print(list(map(lambda i,j,k:i+j+k,a,b,d)))
#or
c=[]
for i,j,k in zip(a,b,d):
    new = i+j+k
    c.append(new)
print(c)

#10.QS

first = ['Aman', 'Rahul']
last = ['Kumar', 'Sharma']

print(list(map(lambda i,j:i+' '+j,first,last)))
#or
new_names=[]
for i,j in zip(first,last):
    new = i+' '+j
    new_names.append(new)
print(new_names)

#11.QS

price = [100, 200, 300]
gst = [18, 36, 54]

print(list(map(lambda x,y:x+y, price,gst)))
#or
total = []
for i,j in zip(price,gst):
    s_um = i+j
    total.append(s_um)
print(total)

#LEVEL FOUR

#12.Qs
#nums = [1, 2, 3, 4]
#print(list(map(lambda sq:sq**3,nums)))

#13.QS
#nums = [1,2,3,4,5,6]
#print(list(map(lambda n:n*2 if n%2==0 else n, nums)))

#14.QS
dates = [
    "2025-01-10",
    "2024-05-12",
    "2023-09-01"
]

def Year(*dates):
    for i in dates:
        return i[0:3]
print(list(map(lambda x:Year(x),dates)))


#or

print(list(map(lambda x:x[0:3],dates)))

#15.QS
sentence = "python map function is awesome"
print(list(map(lambda x:x.upper(),sentence.split())))
def new(sentence):
    up=[]
    for i in sentence.split():
            New = i.upper()
            up.append(New)
    return up

sentence = "python map function is awesome"
print(new(sentence))

print('----------------------------------------------------')

result={i:j for i in range(11) if i%2==0}
print(type(result))
print(result)
'''
'''
marks = [ 20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40]

names = ['Aman', 'Rahul', 'Rohit', 'Arjun', 'Vikas', 'Karan', 'Aditya', 'Nikhil', 'Sahil', 'Akash', 'Priya', 'Sneha', 'Pooja', 'Neha', 'Anjali', 'Kavya', 'Riya', 'Simran', 'Isha', 'Shreya']
new_marks = {len(i):i for i in names}
print(new_marks)
'''

#1.square
'''
n = 5
for i in range(1,n+1):
    for j in range(1,n+1):
        print("*",end=" ")
    print("")
'''
#2.rightangle
'''
n = 5
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if(i >= j):
            print("*", end=" ")
    print("")
'''

#3.uppertringle
'''
n = 5
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i<=j:
            print("*", end=" ")
    print("")
'''
'''
n = 5
for i in range(n,0,-1):
    for j in range(1,n+1,1):
        if i<=j:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print("")
'''     
'''
n = 5
for i in range(n,0,-1):
    for j in range(n,0,-1):
        if(i>=j):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print("")
'''
'''
n=5
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        print('*', end=' ')
    print()
'''
'''
n=5
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if(i>=j):
            print('*', end=' ')
    print()
'''
'''
n = 5
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if(i<=j):
            print('*', end=" ")
    print()
'''
'''
n = 5
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if(i<=j):
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
'''
#        * 
#      * * 
#    * * * 
#  * * * * 
#* * * * * 
'''
n=5
for i in range(1,n+1,1):
    for j in range(n,0,-1):
        if(i>=j):
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
'''
#        * 
#      * * * 
#    * * * * * 
#  * * * * * * * 
#* * * * * * * * * 
'''
n=6
for i in range(1,n+1,1):
    for j in range(1,n-i+1,1):
        print(' ',end=' ')
    for j in range(1,i*2-1+1,1):
        print('*',end=' ')
    print()
'''


''''

class Vehicle:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

class Car(Vehicle):
  def move(self):
    print("Move!")

class Boat(Vehicle):
  def move(self):
    print("Sail!")

class Plane(Vehicle):
  def move(self):
    print("Fly!")

car1 = Car("Ford", "Mustang") #Create a Car object
boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
plane1 = Plane("Boeing", "747") #Create a Plane object

car1.move()
boat1.move()
plane1.move()
print(car1.brand)
print(car1.model)
print(boat1.brand)
print(boat1.model)
print(plane1.brand)
print(plane1.model)
'''
'''
n=5
fact = 1
i=1
while(i<=n):
  fact = fact * i
  i=i+1
print(fact)
'''
'''
def count(n):
  if n >= 11:
    return

  print(n)
  count(n*1)
  
count(1)
'''
'''
def factorial(n):
  if n == 1:
    return 1

  return n*factorial(n-1)

print(factorial(5))
'''

'''
def sum(n):
  if n==0:
    return 0
  return n + sum(n-1)
sum(10)
'''



















































































































        

















