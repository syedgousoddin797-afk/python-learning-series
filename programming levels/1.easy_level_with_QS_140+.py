#SIMPLE IF

#1.Wap to print the square of a number only if it is even.

'''
num = 12
if num%2 == 0:
    print(f'given number {num} is even')

'''

#2.Wap to check whether the character is vowel or not
'''
ch = 'o'
if ch in 'aeiouAEIOU':
    print(f'given character {ch} is vowel')
'''

#3.Wap to print Ascii value of a character only if it is divisible by 9 or 6
'''
ch = 'b'

if ord(ch)%9 == 0 and ord(ch)%6 == 0:
    print(ord(ch))
'''

#4.Wap to print the cube of a number only if it is divisible by 9 or 6
'''
num = 36
if num%9==0 and num%6==0:
    print(f'{num} is divisible by both 6 and 9')
'''

#5.Wap to check whether the given interger is 3 Digit number
'''
num = 1234
if len(str(num)) == 3:
    print(f'{num} = three digit')
'''

#6.Wap to check whether the last digit of a given number is 5
'''
num = 15
strn = str(num)
if strn.endswith('5'):
    print(f'this {num} ends with 5')
'''
#or
'''
if strn[-1] == '5':
    print(f'this {num} ends with 5')
''' 
#7.Wap to check whether the given data is float.
'''
float_num = 12.23
if type(float_num) == float:
    print(f'given {float_num} is float number')
'''

#8.wap to check whether the data is single value data.
'''
val = 'asdfk'
if type(val) in (int, float, complex, bool):
    print(f'given {val} single data type')
'''
#9.Wap to check whether the given character is digit or not.
'''
string = '123'
if string.isdigit():
    print(f'given {string} is digit')
''' 
#10.Wap to check whether the given integer is multiple of 3.
'''
num = 36
if num%3 == 0:
        print(f'given {num} is multiple of 3')

'''

#IF ELSE
'''
#11. Wap to check whether the data is mutable or not.
char = [1,2,3,4]
if type(char) not in (int,float,complex,bool,str,tuple):
    print(f'given {char} is mutable')
else:
    print(f'given {char} is immutable')
'''

#12. Wap to check whether the given character is digit or not. 
'''
digit = 123
if str(digit).isdigit():
    print(f'given {digit} is digit')
else:
    print(f'given {digit} is not digit')
'''

#13. Wap to check whether the given character is special or not. 
'''
ch = '#'
if  ch.isalpha() or ch.isdigit():
    print(f'given {ch} is not special characater')
else:
    print(f'given {ch} is special characater')
'''

#14. Wap to check whether a list consists of middle value or not.
'''
l = [1,2,3,4]
if len(l)%2 == 0:
    print(f'given value does not consist middle value')
else:
    print(f'given value consist middle value')
'''
#15. Wap to check whether the number is even or odd.
'''
num = 13
if num%2==0:
    print('even')
else:
    print('odd')
'''
#16. Wap to check whether the given data is mutable or immutable. 
'''
data = 123
if type(data) in (int,float,complex,bool,tuple,str):
    print('given data is immutable')
else:
    print('given data is mutable')
'''
#17. Wap to check whether 2 values are pointing to the same memory or not.
'''
a = 11
b = 11
if id(a) == id(b):
    print('both values are pointing to the same memory')
else:
    print('both values are not pointing to the same memory')
'''

#18. Consider a tuple of length 2 and check whether the tuple is homogenous or not. 
'''
tup = (1,2)
if type(tup[0]) == type(tup[1]):
    print('tuple is homogenous')
else:
    print('tuple is heterogenous')
'''

#19. Wap to check whether the string is palindrome or not. 
'''
string = '112211'
new_s = string[::-1]
if  string == new_s:
    print(f'given string is palindrome -> {string}')
else:
    print(f'given string is not palindrome -> {string}')

'''

#20. Wap to check whether the number is positive or negative. 
'''
num = 1
if num >= 0:
    print("positive")
else:
    print("negetive")
'''

#ELIF
#21. Wap to check whether the char is uppercase, lowercase, digit or special char.
'''
char = 'sdf'
ch = str(char)
if ch.isupper():
    print("uppercase")
elif ch.islower():
    print("lowercase")
elif ch.isdigit():
    print("digit")
elif ch.isalpha():
    print("upper and lower")
else:
    print("special character")
'''

#22. Wap to check whether the given integer is single digit or two digits or threedigits or more than three digits.
'''
num = 1
new_n = len(str(num))

if new_n == 1:
    print(f'its a single digit {num}')
elif new_n == 2:
    print(f'its a two digit {num}')
elif new_n == 3:
    print(f'its a three digit {num}')
else:
    print(f'more then 3+')
'''

#23. Wap to check the given points are lying in which quadrant.
'''
x = 1
y = 0
if x > 0 and y > 0:
    print('first quadrant')
elif x < 0 and y > 0:
    print('second quardrant')
elif x < 0 and y < 0:
    print('third quardrant')
elif x > 0 and y < 0:
    print('fourth quardrant')
elif x == 0 and y == 0:
    print('origin')
elif x == 0:
    print('x-axis')
elif y == 0:
    print('y-axis')
'''

#24.Wap to find the greatest of 3 numbers. 
'''
a = 1
b = 1
c = 1
if a == b == c :
    print(f'All are equal')
elif a>b or a>c:
    print(f'{a} is greatest')
elif b>a or b>c:
    print(f'{b} is greatest')
else:
    print(f'{c} is greatest')
'''
#or
'''
num = [1,6,8,4,25,78,245,789]
greatest = num[0]

for i in num:
    if i>greatest:
        greatest = i
print(greatest)
'''

#25. Wap to find the smallest of 3 numbers.
'''
a = 23
b = 55
c =11

if a<b or a<c:
    print(f'{a} is smallest')
elif b<a or b<c:
    print(f'{b} is smallest')
else:
    print(f'{c} is smallest')
'''
'''
num = [0,1,6,8,4,25,78,245,789]
smallest = num[0]

for i in num:
    if i < smallest:
        smallest = i
print(smallest)
'''

#26.Wap to check the relation between two integer numbers. (means comparesion or relation)
'''
a = 10
b = 10

if a>b:
    print(f'{a} is greater then {b}')
elif a<b:
    print(f'{b} is greater then {a}')
else:
    print(f'{a} and {b} are equal')
'''

#27. Consider a character input if it is uppercase convert it into lowercase, if it is         
#lowercase convert it into uppercase, if it is digit print the reminder when it is 
#divided by 3 else if it is special character print it’s ASCII value. 
'''
ch = str(input('Enter the character: '))
if ch.isupper():
    print(ch.lower())
elif ch.islower():
    print(ch.upper())
elif ch.isdigit():
    print(int(ch)%3)
else:
    print(ord(ch))
'''

#28.Wap to print ‘Fizz’ if the given number is multiple of three print ‘buzz’ if the    
#given number is multiple of 5 and print ‘Fizzbuzz’ if the number is multiple of  
#both 3 and 5. 
'''
num = 10
if num%5==0 and num%3==0:
    print('FizzBuzz')
elif num%3==0:
    print('Fizz')
elif num%5==0:
    print('Buzz')
'''

#NESTED IF

#29.Wap to login into the Instagram with valid username and password.(enter       
#password only if the user name is valid) 
'''
username = input("enter Username: ")
user = 'Denaercys'
pwd = '123456'
if username == user:
    password = input("enter password: ")
    if password == pwd:
        print("login successfully!!")
    else:
        print("Worng password!! try again")
else:
    print("invalid username")
'''

#30. Wap to print the middle value of a list only if it is string. 
'''
l = [1,2,'mid',2,4,'last']

if len(l) > 0:
    mid = len(l)//2
    if type(l[mid]) == str:
        print(l[mid])
    else:
        print('there is no middle value')
'''

#31.Wap to check whether the character is vowel or consonant. using nested if
'''
ch = input('enter the character: ')

if ch.isalpha():
    if ch in 'aeiouAEIOU':
        print(f'given {ch} is vowel')
    else:
        print(f'given {ch} is consonent')
else:
    print("check the character!!")
'''

#32.Wap to find the greatest of 4 numbers.
'''
a = 1
b = 2
c = 3
d = 4

if a>b:
    if a>c:
        if a>d:
            print(f'{a} is greater')
        else:
            print(f'{d} is greater')
    else:
        if c>d:
            print(f'{c} is greater')
        else:
            print(f'{d} is greater')
else:
    if b>c:
        if b > d:
            print(f'{b} is greater')
        else:
            print(f'{d} is greater')
    else:
        if c > d:
            print(f'{c} is greater')
        else:
            print(f'{d} is greater')
'''

#33. Wap to print the value as it is only if the length of the value is even. 
'''
val = 'sdf'
lth = len(val)

if lth > 0:
    if lth%2 == 0:
        print(val)
    else:
        print('odd')
else:
    print('less then zero')
'''

#34.Wap to print the last value of a list only if it is palindrome string starting with vowel.
'''
l = ['baby', 'tannu', 'aattaa']

item = l[-1][::-1]

if l[-1] == item:
    if l[-1][0] in 'AEIOUaeiou':
        print(l[-1])
'''




#35.Wap to print the reversed string only if it is starting with vowel ,ending with consonant and having a middle value. 
'''
stg = 'I love yobb'
n = len(stg)

if stg[0] in 'aeiouAEIOU':
    if stg[-1] not in 'aeiouAEIOU':
        if n%2 != 0:
            print(stg[::-1])
'''


#36.Wap to find the second greatest of 4 values.
'''
l = [1,2,3,4,5,6,7,8,9,10]

num = max(l)
print(f'first largest value {num} in list')

num1 = l.remove(num)
num2 = max(l)
print(f'second largest value {num2} in list')
'''

#37.Wap to find the second greatest of 4 values.
'''
l = [1,2,3,4,5,6,7,8,9,10]

num = min(l)
print(f'first largest value {num} in list')

num1 = l.remove(num)
num2 = min(l)
print(f'second largest value {num2} in list')
'''

#38. Write a program to print middle Character of the given string only if it is upperCase Character. 

'''
st = 'if you cannot say wrong Thing To Wrong Than are at last of slvary'.split()

st2 = len(st)//2
if st2%2 != 0:
    if st[st2][0].isupper():
        print(st[st2])
'''

#WHILE LOOP

#39.Wap to print python for 5 times.
'''
i = 1
while i<6:
    print('python')
    i=i+1
'''

#40.Wap to print n natural numbers. 
'''
n=20
i=1
while i<=n:
    print(i)
    i=i+1
'''

# 41.Wap to print multiplication table for n.
'''
n = 2
i = 1
while i<=10:
    print(f'{n} * {i} = {i*n}')
    i=i+1
'''

#42.Wap to find the sum of n natural numbers.
'''
n = 5
total = 0
i = 1
while i<=n:
    num = i + total
    total = num
    i=i+1
print(total)
'''

#43. Wap to find the product of n natural numbers or factorial of a number. 
'''
n = 5
fact = 1
i = 1
while i<=n:
    mul = i * fact
    fact = mul
    i = i+1
print(fact)
'''

# 44.Wap to print all the characters of a string.
'''
st = 'if you cannot say wrong Thing To Wrong Than are at last of slvary'

i = 0
while i<len(st):
    print(st[i])
    i=i+1
'''

#45.Wap to print all the characters present at even index of a string. 
'''
st = 'if you cannot say wrong Thing To Wrong Than are at last of slvary'
i=0
while i<=len(st):
      if i%2 == 0:
          print(st[i])
      i=i+1
'''

#46.Wap to extract all the lowercase characters present in a string.
'''
st = 'aBcDeFgHiJkLmNoPqRsTuVwXyZ'
low = ''
i = 0
while i<len(st):
    if st[i].islower():
       low += st[i]
    i=i+1
print(low)
'''

#47.Wap to extract all the vowels present in a string.
'''
st = 'aBcDeFgHiJkLmNoPqRsTuVwXyZ'
vowel = ''
i=0
while i<len(st):
    if st[i] in 'aeiouAEIOU':
        vowel += st[i]
    i=i+1
print(vowel)
'''

#48.Wap to print factors of a integer number. 
'''
n = 12

factor = []
i = 1
while i<=n:
    if n%i == 0:
        factor.append(i)
    i=i+1
print(factor)
'''

# 49.Wap to toggle a string.
'''
st = 'aBcDeFgHiJkLmNoPqRsTuVwXyZ'
new_st = ''
i = 0
while i<len(st):
    if st[i].islower():
        low = st[i].upper()
        new_st += low
    elif st[i].isupper():
        upp = st[i].lower()
        new_st += upp
    i=i+1
print(new_st)
'''

#50.Wap to reverse the given number. 
'''
num = 12345
st = str(num)
nstr = ''
i = 1
while i<=len(st):
    nstr += st[-i]
    i=i+1
print(nstr)
'''

#51.Wap to find the sum of individual digits of a number. 
'''
num = 12345
strn = str(num)
total = 0
i=0
while i<len(strn):
    total += int(strn[i])
    i=i+1

print(total)
'''

# 52. Wap to check whether the number is perfect or not.
'''
num = 28
temp = num
perfect_num = 0
i = 1
while i<num:
    if num%i == 0:
        perfect_num += i
    i = i + 1
if temp == perfect_num:
    print("perfect number")
else:
    print("not an perfect number")
'''

#53.Wap to login to phonepe by entering correct otp.

#54.Wap to run infinite loop until user enters the correct password. 


#55.Wap to extaract all the even integers present in a tuple at odd index. 
'''
tapula = (10, 22, 30, 44, 50, 66, 70, 88)
res =()
i = 0
while i<len(tapula):
    if i%2 != 0:
        if tapula[i]%2 == 0:
            res += (tapula[i],)
    i = i + 1
print(res)
'''

#56.Wap to remove duplicates from a list without converting into set. 
'''
l = [99,88,99,88,77,66,77,66]
l2 = []
i = 0
while i < len(l):
    if l[i] not in l2:
        l2.append(l[i])
    i = i+1

print(l2)
'''

#57.Wap to find the sum of all the odd numbers between the given range.
'''
n = 5
total = 0
i = 1

while i<=n:
    if i%2 != 0:
        total += i
    i = i + 1
print(total)
'''

#58.Wap to find the greatest number in a given list of integers.
'''
l = [1,2,3,5,6,7,4]
gr = 0

i = 0
while i < len(l):
    if l[i] > gr:
        gr = l[i]
    i = i + 1
print(gr)
'''

#59.Wap to find the sum of cube of a number in a string.
'''
n = '12345'
res = 0
i = 0

while i < len(n):
    res += int(n[i]) ** 3
    i = i + 1

print(res)
'''

#60.Wap to check whether the number is Armstrong or not.
'''
n = '153'
temp = n
total = 1
i = 1
while i < len(n):
    total += int(n[i]) ** len(n)
    i = i + 1
print(total)
if int(n) == total:
    print(f'given number {temp} is Armstrong number')
else:
    print('not')
'''

#61.Wap to get the following output. 
#A=’10011100’   B=’00110101’    out=4(count of positions having same values) 
'''
A='10011100'
B='00110101'
count = 0
i = 0

while i<len(A):
    if A[i] == B[i]:
        count += 1
    i += 1
print(count)
'''

#62.Wap to check the given number is prime or not.
'''
n = 7
count = 0
i = 1
while i<=n:
    if n%i == 0:
        count += 1
    i=i+1
if count == 2:
    print(f'given {n} is a prime number')
else:
    print(f'given {n} is not a prime number')
'''

#63.Wap  to check whether the number is palindrome or not.
'''
n = 112211

num = str(n)
rev=''
i = 1

while i<=len(num):
    rev += num[-i]
    i = i + 1
if num == rev:
    print(f'given {num} is palindrome')
else:
    print(f'given {num} is not palindrome')
'''

#64.Wap to find the HCF of two numbers.
'''
a = 60
b = 20

hcf = 0
i = 1

while i<=a and i<=b:
    if a%i == 0 and b%i == 0:
        hcf = i
    i += 1
print(f'the hcf of {a} and {b} is _{hcf}_')
'''

#65.Wap to convert binary to decinaml.// bin()
'''
a = '1010'

decimal = 0
i = 0
while i < len(a):
    decimal = decimal * 2 + int(a[i])
    i = i + 1

print(decimal)
'''

#66. Wap to convert decimal to binary
'''
n = 10

binary = ''

i=0
while n > 0:
    rem = n%0
    binary = str(rem) + binary
    n = n//2
print(binary)
'''

#67.Wap to count the number of words in a string. 
'''
st = 'for a while in a while all while'
count = 1
i = 0
while i<len(st):
    if st[i] == ' ':
        count += 1
    i += 1
print(count)
'''

#68.Wap to guess the number. 
'''
secret = 7

while True:

    guess = int(input("enter the guessing number:"))

    if secret == guess:
        print(f"congrates you guess {7} is correct!!!")
        break
    else:
        print(f"wrong guess, try again!!")
'''

#69.Wap to find the common elements in two sets 
'''
A = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
B = {1, 2, 3, 4, 5, 11, 12, 13, 14, 15}
a = list(A)
C = set()
i = 0
while i < len(a):
    if a[i] in B:
        C.add(a[i])
    i=i+1
print(C)
#------------------------------or-----------------------
#print(A.intersection(B))
#print(A.union(B))
'''

#70.Wap to find the product of all the digits present in a number. 
'''
num = '1234'

product = 1
i=0
while i<len(num):
    product = int(num[i]) * product
    i += 1

print(product)
'''

#FOR LOOP

#71.Wap to print all the integers present in a list.
'''
l = [12,23,34,43,23,35]

for i in l:
    print(i)
'''

#72.Wap to find the length of homogenous tuple without len(). 
'''
t = ('Aman', 'Rahul', 'Priya', 'Sneha', 'Arjun', 'Neha', 'Rohit', 'Pooja', 'Karan', 'Anjali')
count = 0
for i in t:
    count += 1
print(count)
'''

#73.Wap to extract all the even numbers present in a list. 
'''
l = [1,2,3,4,5,6,7,8,9,10]
even=[]
for i in l:
    if i%2 == 0:
       even.append(i)
print(even)
'''

#74.Wap to remove duplicates from list 
'''
l = ['Aman', 'Rahul', 'Priya', 'Aman', 'Sneha', 'Rahul', 'Arjun', 'Priya', 'Neha',1,2,3,4,5,1,2,3,4,5]

newl= []
for i in l:
    if i not in newl:
        newl.append(i)
print(newl)    
'''

#75.Wap to reverse a string without using slicing.
'''
string = 'if you are cannot wrong to worng then you are at last stage of slvary'
rev = ''

for i in string:
    rev = i + rev
print(rev)
'''

#76.wap to extract all the lowercase characters in a string only if the ascii value is even. 
'''
string ='If You Are Cannot Wrong To Worng Then You Are At Last Stage Of Slvary'

lowercase= ''

for i in string:
    if i.islower():
        if ord(i)%2 == 0:
            lowercase = lowercase + i
print(lowercase)
'''

#77.Wap to check whether the last digit of an integer is even or not. 

#78.Wap to extract all the key value pairs from the dictionary only if the keys are of string datatype and values are integers.
'''
data = {
    'name': 'Aman',
    'age': 21,
    101: 500,
    'salary': 25000,
    'city': 'Bidar',
    102: 'Python',
    'marks': 93
}
new_data = {}

for i,j in data.items():
    if type(i) == str and type(j) == int:
        new_data[i]=j
print(new_data)
'''

#79.Wap to extract key value pairs from the dictionary only if both keys and values are exactly same.
'''
data = {
    'Aman': 'Aman',
    'age': 21,
    101: 101,
    'Python': 'Java',
    'city': 'city',
    500: 500,
    'name': 'Aman',
    10: 20
}

newd = {}

for i,j in data.items():
    if i == j:
        newd[i] = j
print(newd)
'''

#80.Wap to get the following output using len function. 
#              S=’power star’ 
#             Out={‘power’:5,’star’:4}
'''
s = 'power star'
news = s.split()

out = {}

for i in news:
    out[i]=len(i)
print(out)
'''

#81.Wap to get the following output. 
#              S=’power star’ 
#              Out={‘power’:’rewop’,’star’:’rats’} 
'''
s='power star'.split()
out = {}

for i in s:
    out[i]=i[::-1]

print(out)
'''

#82. wap to extract all the non default  values from a list.
'''
l = [
    False,
    None,
    0,
    0.0,
    0j,
    '',
    [],
    (),
    {},
    set(),
    list(),

    True,
    1.1,
    1+1j,
    'string',
    [1, 'list'],
    (1, 'tuple'),
    {1, 2, 3},
    {1: 2, 2: 1}
]

new = []

for i in l:
    if i:
        new.append(i)
print(new)
'''

#83.Wap to check whether the list is homogenous or not. 
'''
a = [10, 20, 30, 40, 'asd', 60, 70, 80]
b = 0

for i in a:
    if type(i) != type(a[0]):
        print("heterogenous")
        break
else:
    print("homogenous")
'''

#84.Wap to replace the space by * present in a string 
'''
string ='If You Are Cannot Wrong To Worng Then You Are At Last Stage Of Slvary'
newS = ''

for i in string:
    if i == ' ':
        newS += '*'
    else:
        newS += i

print(newS)
'''

#85.Wap to count the number of occurrence of a specified character. 
'''
n = 'a'

string ='If You Are Cannot Wrong To Worng Then You Are At Last Stage Of Slvary'

count = 0

for i in string:
    if i == n:
        count+=1
print(count)
'''

#86. Wap to get the following output. 
#                   S=’always keep smiling’ 
#                   Out-‘syawla peek gnilims’ 
'''
s='always keep smiling'.split()
out=''

for i in s:
    out += i[::-1]+' '

print(out)
'''

#87. Wap to get the following output. 
#                     In=’push maadi kushi padi’ 
#                     Out={‘push’:’ph’,’maadi’:’a’,’kushi’:’s’,’padi’:’pi’} 
'''
In='push maadi kushi padi'.split()

out = {}

for i in In:
    if len(i)%2 == 0:
        fl = i[0]+i[-1]
        out[i]=fl
    else:
        midn = len(i)//2
        mid = i[midn]
        out[i] = mid
print(out)
'''

#88.Wap to toggle a string. 
'''
string ='If You Are Cannot Wrong To Worng Then You Are At Last Stage Of Slvary'

toggle = ''

for i in string:
    if i.islower():
        toggle += i.upper()
    else:
        toggle += i.lower()
print(toggle)
'''

#89.Wap extract upper, lower, digit and special characters present in a string to different. 
#output variable 

'''
s = "AbC12@#xY5"
lower = ''
upper = ''
digit = ''
special = ''
for i in s:
    if i.islower():
        lower += i
    elif i.isupper():
        upper += i
    elif i.isdigit():
        digit += i
    else:
        special +=i

print(f'lower={lower}\nupper={upper}\ndigit={digit}\nspecial={special}')
'''

#90. Wap to get the following output. 
                 #S=’hai hello ‘ 
                 #Out={‘hai’:’ai’,’hello:’eo’}
'''
s = 'hai hello'.split()
out = {}


for i in s:
    vl = ''
    for j in i:
        if j in 'aeiouAEIOU':
            vl += j
            out[i] = vl

print(out)
''' 

#91. Wap to get the following output. 
#S=[‘jiocinema.com’,’file.py’,’web.html’,’amazom.com’,’www.org’] 
#Out=[‘com’,’py’,’html’,’org’]
'''
s=['jiocinema.com','file.py','web.html','amazon.com','www.org']

out=[]
new=[]
for i in s:
    v = i.split('.')
    out.append(v)

length = len(out)

for j in range(0,length,1):
    new.append(out[j][1])
    
print(new)
'''

#92. Wap to get the following output. 
#S=[‘jiocinema.com’,’file.py’,’web.html’,’amazom.com’,’www.org ’python.py’] 
#Out={‘com’:[‘jiocinema’,’amazon’],’py’:[‘file’,’python’],’html’:[‘web’],’org’:[‘www’]}
'''
s = ['jiocinema.com','file.py','web.html','amazon.com','www.org','python.py']
out={}

for i in s:
    name, ext = i.split('.')

    if ext not in out:
        out[ext]=[]

    out[ext].append(name)

print(out)
'''

#93.Wap to get the following output. 
#                L=[‘hai’,34,3.4,’hello’,90,’byebye’] 
#                Out={‘hai’:’hi’,’hello’:’ho’,’byebye’:’be’} 
'''
L=['hai',34,3.4,'hello',90,'byebye']
Out = {}

for i in L:
    if type(i) == str:
        val=i[0]+i[-1]
        Out[i]=val
print(Out)
'''

#94.wap to get the following output. 
#                In=’hello’ 
#                Out={0:’h’,1:’e’,2:’l’,3:’l’,4:’e’} 
'''
In='hello'
out={}

for i in In:
    out[In.index(i)] = i

print(out)
'''

#95.Wap to extract all the string values present in list only if the string is palindrome. 
'''
s = ['madam', 'python', 'level', 'hello', 'racecar', 'world', 'radar', 'apple', 'noon']
out= []
for i in s:
    if i[::-1] == i:
        out.append(i)
print(out)
'''

#96.Wap to return the positions of vowels present in the given string. 
'''
string ='If You Are Cannot Wrong To Worng Then You Are At Last Stage Of Slvary'
positions = []
for i in string:
    if i in 'AEIOUaeiou':
        positions.append(string.index(i))
        positions.append('->')
        positions.append(i)
print(positions)
'''

#97.Wap to check whether the given collection is having nested collection or not. 
'''
nested = [1,2,3,[1,23,4],9,23,23]

for i in nested:
    if isinstance(i,(list,tuple,set,dict)):
        print(True)
        break
else:
    print(False)
'''

#98.Wap to count the number of words in a string. 
'''
string ='If You Are Cannot Wrong To Worng Then You Are At Last Stage Of Slvary'

count=1

for i in string:
    if i == ' ':
        count +=1
print(count)
'''

# 99.Wap to check whether the number is neon number or not. 
#            N=9→9**2=81→8+1=9 
'''
n = 9
sum_ = 0

sq = n ** 2

for i in str(sq):
    sum_ += int(i)

if n == sum_:
    print('neon number')
else:
    print('non-neon number')
'''

#100.Wap to find the longest word in a string. 
'''
string ='If You Are Cannot Wrong To Worng Then You Are At Last Stage Of Slvary'.split()
longest = 0
for i in string:
    if len(i) > longest:
        longest = len(i)
print(longest)
'''

#101.Wap to replace the special character present in a string by space. 

'''
s = "Aman@Python#Full$Stack%Developer&2026!"

news= ""

for i in s:
    if i.islower() or i.isupper():
        news += i
    else:
        news += ' '

print(news)
'''

#102.wap to print the square of all the integers present in a list. 
'''
l = [2, 5, 7, 10, 12, 15, 20]

newl = []

for i in l:
    newl.append(i ** 2)

print(newl)
'''

#103.Wap to extract all the odd number present at even index from a list. 
'''
l = [15, 8, 22, 7, 14, 19, 30, 11, 26, 5, 42, 13]
odd = []

for i in range(len(l)):
    if i%2 == 0:
        if l[i]%2 == 1:
            odd.append(l[i])
print(odd)
'''

#104.Wap to extract all the mutable values present in a tuple. 
'''
t = (10, [20, 30], "hello", {40, 50}, 60, {"a": 1}, 70)

mutable = []

for i in t:
    if type(i) in (list,set,dict):
        mutable.append(i)
print(mutable)
'''

#105.Wap to get the following output. 
#               In=’10100011231’ 
#               Out=’010111000’    ( 0→1 and 1→0 if it is other than 0 &1 ignore) 

'''
In='10100011231' 
Out=''

for i in In:
    if i == '1':
        Out += '0'
    elif i == '0':
        Out += '1'
print(Out)
'''

#106.Wap to get the following output. 
#              In=’abacbaacc’ 
#              Out={‘a’:4,’b’:2,’c’:3} 
'''
In='abacbaacc'
Out={}


for i in In:
    if i not in Out:
        Out[i] = 1
    else:
        Out[i] = Out[i] + 1
print(Out)
'''

#107.wap to extract keyvalue pair from the dictionary only if the key is Boolean datatype. 
'''
d = {
    True: "Python",
    "name": "Aman",
    False: 100,
    25: "SQL",
    "city": "Bangalore",
    True: "Django",
    3.14: "HTML"
}

Bool = {}

for i in d:
    if type(i) == bool:
        Bool[i]=d[i]

print(Bool)
'''

#108.Wap to get the following output. 
#                 In=’127342’ 
#                 Out=’242173’  (extract even and odd digits separately and concatenate both) 
'''
In = '127342'
even = ''
odd = ''

for i in In:
    if int(i)%2 == 0:
        even += i
    else:
        odd += i
print(odd + even)
'''

#109.Wap to check whether the string is having only lowercase or not using continue. 

s = "pythonprogramming"
'''
flag = True
for i in s:
    if i.islower():
        continue
    else:
        flag = False
        break
print(flag)
'''

#110.Wap to find the sum  square of individual digits of a string. 
'''
s = "583241"

sq = ''

for i in s:
    s = int(i) ** 2
    sq += str(s) + ' '
print(sq)
'''

#NESTED FOR LOOP 

#111. Wap to get the following output. without length function. 
#             S=’power star’ 
#             Out={‘power’:5,’star’:4} 
'''
s = 'power star'.split()
out ={}

for i in s:
    count = 0
    for j in i:
        count += 1
    out[i]=count
        
print(out)
'''

#112. Wap to get the following output. 
#              S=’power star’ 
#             Out={‘power’:2,’star’:1}   (no of vowels is key) 
'''
s = 'power star'.split()
out ={}

for i in s:
    count = 0
    for j in i:
        if j in ('AEIOUaeiou'):
            count += 1
    out[i] = count

print(out)
'''

#113. Wap to get the following output. 
#             S=’kabab is love’ 
#             Out={‘kabab’:[‘babak’,2,’kbb’],’is’:[‘si’,1,’i’],’love’:[‘evol’,2,’lv’]} 
#                               [reverse,no of vowels,char at even index] 
'''
s = 'kabab is love'
s = s.split()
out = {}

for i in s:
    rev=i[::-1]

    count=0
    for j in i:
        if j in ('aeiouAEIOU'):
            count+=1
    even = i[::2]
            
    value=[rev,count,even]
    out[i] = value
print(out)
'''

#114. Wap to get the following output. 
#              S=’kabab is love’ 
#              Out={‘kb’:(‘kbb’,3,’bbk’),’is’:(‘s’,1,’s’),’le’:(‘lv’,2,’vl’)} 
#                            { 1st+last char:  (consonant,no of consonant,rev of consonant)}
'''
s= 'kabab is love'
s = s.split()
out={}

for i in s:
    count=0
    consonant=''

    for j in i:
        if j not in ('aeiouAEIOU'):
            count +=1
            consonant +=j
    fir_lst=i[0]+i[-1]

    out[fir_lst]=(consonant,count,consonant[::-1])

print(out)
'''         

#115.Wap to get the following output. 
#                In=[100,200,35,40,60] 
#                Out=[335,235,400,395,375] (total sum-value)
'''
In = [100, 200, 35, 40, 60]

out = []
Sum = 0

for i in In:
    Sum = Sum + i

for i in In:
    for j in In:
        if i==j:
            out.append(Sum-j)
print(out)
'''
#or
'''
In=[100,200,35,40,60]

newl=[]

Sum = sum(In)

for i in In:
    newl.append(Sum-i)

print(newl)
'''

#117. Wap to get the following output 
#                  In=[100,200,50,400,300] 
#                  N=300 
#                  Out=[[100,200],[300]] 
'''
In=[100,200,50,400,300]
N = 300
out=[]

for i in In:
    if i == N:
        out.append([i])

    for j in In:
        if N == i + j and i<j:
            out.append([i,j])
print(out)
'''

#118.Wap to check whether the number is strong or not.
'''
num = 145
temp = num
isStrong = 0

for i in str(num):
    fact = 1
    for j in range(1,int(i)+1):
        fact = fact * j
    isStrong = isStrong + fact

if temp == isStrong:
    print(f'given number is strong number')
else:
    print(f'given number is not strong number') 
'''


#119.Wap to get the following output. 
#                  In={10:’star’,20:’bye’,30:’moon’,40:’apple’} 
#                  Out={10:’a’,20:’e’,30:’oo’,40:’ae’} 
'''
In={10:'star',20:'bye',30:'moon',40:'apple'}

out={}

for i,j in In.items():
    vowel = ''
    for k in j:
        if k in ('aeiouAEIOU'):
            vowel += k
    out[i]=vowel
print(out)
'''

#120. Wap to get the following output. 
#                   In=[‘hello’,227,3.4,’last’,189,34] 
#                   Out=[722,981,43] 
'''
In=['hello',227,3.4,'last',189,34] 

out = []

for i in In:
    if type(i) == int or type(i) == float:
        rev = str(i)[::-1]
        out.append(rev)

print(out)
'''

#Functions:  

#121.Wap to check whether the number is strong or not. 
'''
def isStrong(num):
    temp = num
    isStrong = 0

    for i in str(num):
        fact = 1
        for j in range(1,int(i)+1):
            fact = fact * j
        isStrong = isStrong + fact

    if isStrong == temp:
        print("isStrong",isStrong)
    else:
        print("is not Strong",isStrong)

isStrong(145)
'''

#122.Wap to print the strong numbers between the given range. 

'''
def strongSeq(start,end):
    strong_list = []
    for i in range(start,end+1):

         temp = i
         isStrong = 0

         for j in str(i):
             fact = 1
             for k in range(1,int(j)+1):
                 fact = fact * k
             isStrong = isStrong + fact

         if temp == isStrong:
             strong_list.append(isStrong)
    print(strong_list)

strongSeq(1,100000)
'''

#123.Wap to find the nth strong number. 

#124.Wap to check whether the number is arm strong or not. 
'''
def armStrong(num):

    temp = num
    n = len(str(num))
    armStrong = 0
    for i in str(num):
        extract = int(i) ** n
        armStrong = armStrong + extract
    if temp == armStrong:
        print(f'given {temp} number is Armstrong number')
    else:
        print(f'given {temp} is not Armstrong number')

armStrong(153)
'''

#125.Wap to print the arm strong numbers between the given range. 

#130.Wap to check whether the number is prime or not. 
'''
def isPrime(num):

    count = 0
    for i in range(1,num+1):
        if i%2 == 0:
            count += 1
    if count == 2:
        print(f'given {num} number is prime')
    else:
        print(f'given {num} number is not prime')
isPrime(7)
'''

#136.Wap to check whether the number is palindrome or not. 
'''
def palindrome(num):
    temp = str(num)
    rev = ''
    for i in str(num):
        rev = i + rev

    if temp == rev:
        print(f'given number {temp} is palindrome')
    else:
        print(f'given number {temp} is not palindrome')

palindrome(112211)
'''

#136.Wap to check whether the number is palindrome or not. 
'''
def anagram(str1,str2):

    if sorted(str1) == sorted(str2):
        print(f'given strings are anagram')
    else:
        print(f'given strings are not anagram')

anagram('asdf','fdsa')
'''





























































































































































































































        
        
        




















































































































































































































































































































































































                      



























































































































































































































































































































































































































































































    
    
        

















































    
