#Level one

# 1. Print numbers from 1 to 50 using a while loop.
'''
i = 1
while i<= 50:
    print(i)
    i+=1
'''
#2. Print all odd numbers from 1 to 30.
'''
i = 1
while i<=30:
    if i%2 == 1:
        print(i)
    i+=1
'''

#3. Print all even numbers from 2 to 40.
'''
i = 2
while i <= 40:
    if i%2 == 0:
        print(i)
    i+=1
'''

#4. Print numbers from 10 to 1 in reverse order.
'''
i = 20
while i>=1:
    print(i)
    i-=1
'''

#5. Print the first n multiples of a given number.
'''
n = int(input("enter the input:"))
i = 1
while i<=10:
    print(f'{n} * {i} = {n*i}')
    i+=1
'''

#6. Print the square of each number from 1 to 15.
'''
i = 1
while i<=15:
    print(f'sq of {i} = {i**2}')
    i+=1
'''

#7. Print the cube of each number from 1 to 10.
'''
i = 1
while i<=10:
    print(f'cube of {i} = {i**3}')
    i+=1
'''

#8. Print the first n terms of the Fibonacci series
'''
n = 10

a = 0
b = 1

i = 0
while i<=n:
    print(a)
    c= a+b
    a = b
    b = c
    i+=1
'''
'''
a=0
b=1
for i in range(11):

   print(a)
   c=a+b
   a = b
   b = c
'''

#9. Print all numbers divisible by 5 from 1 to 100.
'''
arr = []
i=1
while i<=100:
    if i%5 == 0:
        arr.append(i)
    i+=1
print(arr)
'''

#10. Print numbers from n to 1 (reverse counting).
'''
n = 10

for i in range(n,1,-1):
    print(i)
'''

#11. Print all two-digit numbers using a while loop.
'''
i = 10
while i<=99:
    print(i)
    i+=1
'''

#12. Print numbers that are divisible by both 3 and 7 between 1 and 100.
'''
for i in range(1,100,1):
    if (i%3 == 0 and i%7 == 0):
        print(i)     
'''

#13.Print the ASCII values of characters A to Z.
'''
for i in range(97, 123, 1):
    print(chr(i))

for i in range(65, 91, 1):
    print(chr(i))
'''

#14. Print the factorial of numbers from 1 to 5 using a while loop.
'''
n = 1
for i in range(1,5,1):
    n += n * i
    
print(n)
'''

#15. Print the sum of numbers from 1 to 100.

'''
total = 0
for i in range(1,101,1):
    total += i
print(total)
'''
'''
print(sum(range(1,101)))
'''
#Print numbers from -10 to 10.
'''
for i in range(-10, 10, 1):
    print(i)
'''

#17. Print every third number starting from 1, up to 30.
'''
for i in range(1,30,3):
    st = str(i)
    if st[0] == '1':
        print(i)
'''

#18. Print the multiplication table of 7 using a while loop.
'''
i = 1
while i<=10:
    print(f'{7} * {i} = {i*7}')
    i+=1
'''

#19. Print all numbers from 1 to n that are divisible by a user-input number.

'''
div = int(input('enter the number for divisible:'))
rang = int(input('enter the number for sequence:'))

for i in range(1,rang,1):
    if i%div == 0:
        print(i)
'''

#20. Print the sum of squares of the first n natural numbers.
'''
n = int(input("enter the number"))

total = 0
for i in range(1,n,1):
    sq = i ** 2
    total += sq
print(total)    
'''

#21. Find the sum of digits of a given number.
'''
n = int(input("enter the number:"))

total = 0
for i in range(1,n+1,1):
    total += i
print(total)
'''

#22. Reverse a given number using a while loop.
'''
n = 123456789
st = str(n)
rev = ''
i = 0
while i< len(st):
    rev = st[i] + rev
    i+=1
print(rev)
'''

#23. Count the number of digits in a given number.
'''
num = 1233445
count = 0
for i in str(num):
    count += 1
print(count)
'''

#24. Check if a given number is a palindrome.
'''
num = 11221

palindrome = str(num)[::-1]

if num == int(palindrome):
    print(" is palindrome")
else:
    print("is not palindrome")
'''

#25. Find the product of all digits of a given number.
'''
num = 234
tem = str(num)
product = 1

for i in tem:
    product = product * int(i)
print(product)
'''
'''
num = 234

pro = 1
i = 0
while num>0:
    digit = num%10
    pro = pro * digit
    num = num//10
    i+=1
print(pro)
'''

#26. Find the sum of even digits of a given number.
'''
num = 123456789

total = 0
i=0
while num>0:
    digit = num%10
    if digit%2 == 0:
        total += digit
    num = num//10
print(total)
'''

#27. Find the sum of odd digits of a given number.
'''
num = 123456789
total = 0
i=0
while num>0:
    digit = num%10
    if digit%2 != 0:
        total += digit
    num = num//10
print(total)
'''

#28. Generate all prime numbers between 1 and 100.

'''
for i in range(1,100,1):
    count = 0
    for j in range(1,i+1,1):
        if i%j == 0:
            count += 1
    if count == 2:
        print(i)
'''

#29. Find the smallest digit in a given number.
'''
num = 9872354
st = str(num)

temp = st[0]
for i in st:
    if i < temp:
        temp = i
print(temp)
'''

#30. Find the largest digit in a given number.
'''
num = 8729354
st = str(num)

temp = st[0]
for i in st:
    if i > temp:
        temp = i
print(temp)
'''

#31. Find the GCD of two numbers using a while loop.
'''
n1 = 12
n2 = 8
gcd = 0
i=1
while i<=n1:
    if n1%i==0 and n2%i == 0:
        if i>gcd:
            gcd = i
    i+=1
print(gcd)
   '''

#32. Find the LCM of two numbers using a while loop.
'''
n1 = 10
n2 = 5
lcm = n1

i=n1
while i<=12:
    if i%n1==0 and i%n2==0:
            lcm = i
            break
    i+=1
print(lcm)
'''

#33. Check if a number is an Armstrong number.
'''
n = 153

st = str(n)

arm = 0
for i in st:
    arm += int(i) ** len(st)

if n == arm:
    print("is armstrong number")
else:
    print("is not armstrong number")
'''

#34. Generate all Armstrong numbers between 1 and 500.
'''
for i in range(1,501,1):
    st = str(i)
    arm = 0
    for j in st:
        arm += int(j) ** len(st)
    if arm == int(st):
        print(i)
'''

#35. Find the sum of prime numbers between 1 and n.
'''
n = 100

psum = 0

for i in range(1,n+1,1):
    count = 0
    for j in range(1,i+1,1):
        if i%j == 0:
            count += 1
    if count == 2:
        psum += i
print(psum)
'''

#36. Generate all perfect numbers between 1 and 1000.
'''
for i in range(1, 1200, 1):
    psum = 0
    for j in range(1, i, 1):
        if i%j == 0:
            psum = psum + j
    if psum == i:
        print(psum)
'''

#37. Check if a number is a perfect number.
'''
n = 28
perfect = 0
for i in range(1,n,1):
    if n%i == 0:
        perfect += i
if perfect == n:
    print('is perfect number')
else:
    print('is not perfect number')
'''

#38. Count the number of prime digits in a given number.
'''
num =234678653219976
countN = 0
for i in str(num):
    st = int(i)
    count = 0
    for j in range(1,st+1,1):
        if st%j == 0:
            count += 1
    if count == 2:
        countN += 1
        print(f'is prime --> {i}')
print(f'total number prime digit present in the number -> {countN}')
'''

#39. Generate all composite numbers between 1 and 100.
'''
for i in range(1, 101, 1):
    count = 0
    for j in range(1, i+1, 1):
        if i%j == 0:
            count += 1
    if count > 2:
        print(i)
'''

#40. Find the difference between the sum of even and odd digits of a given number.
'''
num = 987654321

even = 0
odd = 0

for i in str(num):
    if int(i)%2 == 0:
        even += int(i)
    else:
        odd += int(i)
difference = odd - even
print(difference)
'''

#LEVEL TWO

#1. Find the second-largest number among three numbers without using max() or sort()
'''
a=70
b=30
c=60

if (a>b and a<c) or (a<b and a>c):
    print('a is second greatest number')
elif (b>a and b<c) or (b<a and b>c):
    print('b is second greatest number')
else:
    print('c is second greatest number')
'''

#2. Check whether three given sides form a valid triangle and identify the type of triangle
'''
a = 5
b = 5
c = 5

if a+b>c and a+c>b and b+c>a:

    if a == b == c:
        print("valid equilateral triangle")
    elif a == b or b == c or a == c:
         print("valid iosceles tringle")
    else:
        print("scalene triangle")
else:
    print("invalid triangle")
'''

#3. Create a grading program that displays both the grade and whether the student passed or failed
'''
marks = 100

match marks:
    case marks if marks >= 90 and marks <= 100:
        print("Pass - Grade A+")
    case marks if marks >= 75 and marks < 90:
        print("pass - Grade A")
    case marks if marks >= 60 and marks <75:
        print("pass - Grade B+")
    case marks if marks >= 45 and marks < 60:
        print("pass - Grade B")
    case marks if marks >=35 and marks < 45:
        print("just pass - Grade C")
    case marks if marks >= 0 and marks < 35:
        print("failed")
'''

#4. Create a menu-driven banking program for balance check, deposit, withdrawal, and exit
'''
balance = 10000

while True:

    print("\n -------bank menu--------")
    print("1. check Balance")
    print("2. Deposit")
    print("3. withdraw")
    print("4. Exit")

    choice = int(input("enter your choices: "))

    match choice:
                 case 1:
                     print(f'Your balance is {balance}')
                 case 2:
                     deposite = float(input("enter the deposite amount: "))
                     if deposite > 0:
                         balance = deposite + balance
                         print("deposited successfully completed")
                     else:
                         print("invalid amount entered")    
                 case 3:
                     withdraw = float(input("Enter the withdraw amount: "))
                     if withdraw <= 0:
                         print("invalid amount")
                     elif withdraw > balance:
                         print("insufficinet fund")
                     else:
                         balance -= withdraw
                         print(f"{withdraw} successfully")
                 case 4:
                     print("Thank you banking with us, have good day")
                     break
                 case _:
                     print("invalid choice")
'''                     
                    
                        
#5. Reverse a number using a loop and check whether it is a palindrome. 
'''
num = 112211
rev = ""

for i in str(num):
    rev = i + rev
if num == int(rev):
    print("is palindrome")
else:
    print("is not palindrome")
'''

#6. Find the second-largest digit in a number without converting it to a string. 
'''
num = 123456
second = 0
first = 0
i = 0
while num > 0:
    digit = num%10
    if digit > first:
       second = first
       first = digit

    elif digit > second and digit != first:
        second = digit
        
    num = num//10
    i+=1

print(second)
'''

#7. Print all prime numbers within a given range. 
'''
num = 100

for i in range(1,100,1):
    count = 0
    for j in range(1,i+1,1):
        if i%j == 0:
            count += 1
    if count == 2:
        print(i)
'''

#8. Check whether a number is an Armstrong number without converting it to a string.
'''
num = 153
original = num

temp = num
count = 0

i=0
while temp>0:
     count += 1
     temp = temp//10
     i+=1

arm = 0

while num>0:
    digit = num%10
    arm += digit ** count
    num = num//10
    i += 1

if arm == original:
    print("is Armstrong number")
else:
    print("is not an Armstrong number")
'''

#9. Find the GCD of two numbers without using a built-in GCD function. 
'''
n1 = 14
n2 = 35

gcd = 0
for i in range(1,n2+1,1):
    if n1%i == 0 and n2%i == 0:
        gcd = i
print(gcd)
'''

#10.Generate Fibonacci numbers up to n terms and identify which generated values are prime
'''
n= 25
a = 0
b = 1

for i in range(1,n+1,1):
    print("fibonacci",a)

    if a<2:
        print("not prime")

    else:
        prime = True

        for j in range(2,a,1):
            if a%j == 0:
                prime = False
                break

        if prime:
            print("prime")
        else:
            print("not prime")
    
    temp = a + b
    a = b
    b = temp
'''


#11.Using a loop and break, find the first prime number greater than a given number.
'''
n = 8

candidate = n + 1

while True:

    prime = True

    for i in range(2,candidate):
        if i%candidate == 0:
            prime = False
            break
    if prime:
        print("first prime is", candidate)
        break

    candidate+=1
'''

#12.Using break, search for a given element in a list and stop the loop once the element is found.
'''
l = [1,2,3,4,5,6,7,8,9]
num = 5
for i in l:
    if i == num:
        print("number found",i)
        break
'''

#13.Use continue to print all numbers from 1 to N except multiples of 3 and 5. 
'''
n =100
for i in range(1,n,1):
    if i%2 == 0 and i%5 == 0:
        continue

    print(i)
'''

#14.Print the multiplication tables from 1 to 10 using nested loops. 

'''
for i in range(1, 11, 1):
    for j in range(1, 11, 1):
        print(f'{i} * {j} = {i*j}')
'''

#15. Find all factors of a given number using a loop and determine whether the number is prime or composite. 
'''
num = 50
for i in range(1, num+1, 1):
        if num%i == 0:
            print(f"factor of {num} -> {i}")
            count = 0
            for j in range(1,i+1,1):
                if i%j == 0:
                    count += 1
            if count == 2:
                print("prime")
            else:
                print("Composite")
            
'''

#16.Print a right-angled triangle pattern using nested loops.

'''
n = 5

for i in range(1, n+1):
    for j in range(1, n+1):
        if(i>=j):
            print(i,j, end=" ")
        else:
            print(" ", end=" ")
    print(" ")
'''

#17.Keep accepting numbers from the user until a negative number is entered using break, then display the sum of all positive numbers entered
'''
total = 0
i = 0
while True:
    num = int(input("enter the numbers: "))

    if num < 0:
        break
    else:
        total+=num
    i += 1
print("sum : ",total)
'''

#18. Find the first non-repeating character in a string. 
'''
st = 'hello everyone how are you'

for i in st:
    ch = i
    count = 0
    for j in st:
        if i == j:
            count +=1
    if count == 1:
        print(i)
        break
'''

#19. Find the first repeated character in a string. 
'''
st = 'hello everyone how are you'

for i in st:
    rep = i
    count = 0
    for j in st:
        if i == j:
            count += 1
    if count > 2:
        print(i)
        break
'''

#20.Check whether two strings are anagrams without using sorted(). 
'''
st1 = "hello"
st2 = "olle"

if len(st1) == len(st2):
    isAnagram = True

    for i in st1:
        count1 = 0
        count2 = 0

        for j in st1:
            if i == j:
                count1+=1

        for j in st2:
            if i == j:
                count2+=1

        if count1 != count2:
            isAnagram = False
            break
    if isAnagram:
        print("it is anagram")
    else:
        print("it not anagram")
else:
    print("it not anagram")          
'''

#21. Find the character with the highest frequency in a string. 
'''
st = 'hello everyone how are you'

count1 = 0
char = ""

for i in st:
    count2 = 0
    for j in st:
        if i == j:
            count2+=1
    if count2>count1:
        count1 = count2
        char = i
print(f"character is-- {char} --and frequency {count1}")
'''

#22.Remove duplicate characters while preserving their first-occurrence order.
'''
st = 'hello everyone how are you'

first_occ = ""

for i in st:
    if i not in first_occ:
        first_occ += i
    else:
        first_occ += " "

print(first_occ)
'''

#23.Count vowels, consonants, digits, spaces, and special characters in a string. 
'''
st = "Hello World! 123 Python@2026 #Code"


vowels = 0
consonents = 0
digits = 0
spaces = 0
sp_char = 0

for i in st:
    if i in "aeiouAEIOU":
        vowels += 1
    elif i.isalpha():
        consonents += 1
    elif i.isdigit():
        digits += 1
    elif i in " ":
        spaces += 1
    else:
        sp_char += 1

print(f"vowels = {vowels} consonents = {consonents} digits = {digits} spaces = {spaces} special_char = {sp_char}")
'''

#24. Find the second-largest unique element in a list without using sort() or max(). 
'''
lst = [45, 12, 89, 34, 89, 67, 23, 45, 78, 67]

first = 0
second = 0

for i in lst:
    if i>first:
        second = first
        first = i

    elif i != first and i>second:
        second = i
print(second)
'''

#25.Remove duplicates from a list while preserving the original order. 
'''
lst = [10, 20, 10, 30, 40, 20, 50, 30, 60, 10, 40]

non_dp = []

for i in lst:
    if i not in non_dp:
        non_dp.append(i)
print(non_dp)
'''

#26. Find all duplicate elements in a list. 
'''
lst = [10, 20, 30, 20, 40, 50, 10, 60, 30, 70, 40, 20]

lst2 = []

for i in lst:
    count=0
    for j in lst:
        if i == j:
            count+=1
    if count >= 2 and i not in lst2:
        lst2.append(i)
print(lst2)
'''

#27.Given numbers from 1 to N with one number missing, find the missing number.
'''
lst = [1, 2, 3, 4, 5, 7, 8, 9, 10]

mis_n = 0

for i in range(1,11,1):
    if i not in lst:
        mis_n = i

print(f" missing number is = {mis_n} ")
'''

#28. Move all zeroes to the end of a list while preserving the order of non-zero elements
'''
lst1 = [0, 5, 0, 3, 8, 0, 2, 0, 7, 4]

lst2 = []
lst3 = []

for i in lst1:
    if i == 0:
        lst2.append(i)
    else:
        lst3.append(i)
print(lst3+lst2)
'''

#29. Flatten a nested list such as [[1,2], [3,4], [5,6]].
'''
lst1 = [[1,2], [3,4], [5,6]]

lst2 = []

for i in lst1:
    for j in i:
        lst2.append(j)
print(lst2)
'''

#30. Find elements that occur in exactly one of two sets
'''
set1 = {10, 20, 30, 40, 50}
set2 = {40, 50, 60, 70, 80}

print(set2.symmetric_difference(set1))
'''

#33. Find the most frequent element in a list using a dictionary. 
'''
lst = [10, 20, 30, 20, 40, 10, 20, 50, 30, 20, 40]
dic = {}

for i in lst:
    count = 0
    for j in lst:
        if i == j:
            count +=1
    if i not in dic:
        dic[i] = count
highest = 0
element = 0

for j in dic:
    if dic[j] > highest:
        highest = dic[j]
        element = j

print("dictionary",dic)
print("element: ",element)
print("Highest frequence: ",highest)
'''

#34. Find the dictionary key having the highest value.
'''
dic = {
    "Batman": 87,
    "Iron Man": 95,
    "Thor": 91,
    "Hulk": 89,
    "Captain America": 93,
    "Spider-Man": 97
}

max_val = 0
key = ""

for i in dic:
    if dic[i] > max_val:
        max_val = dic[i]
        key = i
print(key,":",max_val)
'''     

#35. Merge two dictionaries and handle duplicate keys according to a specified rule.
'''
dic1 = {
    "Batman": 87,
    "Iron Man": 95,
    "Thor": 91
}

dic2 = {
    "Iron Man": 98,
    "Thor": 89,
    "Hulk": 94
}

dic3 = {}

for i in dic1:
    for j in dic2:
        if i == j:
            if dic1[i] > dic2[j]:
                dic3[i] = dic1[i]
            elif dic2[j] > dic1[i]:
                dic3[j] = dic2[j]
        elif i not in dic3:
            dic3[i] = dic1[i]
        elif j not in dic3:
            dic3[j] = dic2[j]
print(dic3)
'''

#36.Create a character-frequency dictionary for a string
'''
st = "Create a character-frequency dictionary for a string"

dic = {}

for i in st:
    count = 0
    char = ''
    for j in st:
        if i == j:
            count+=1
            char = i
    dic[char] = count
print(dic)
'''

#37.Group words by their first character using a dictionary. 
'''
words = "apple ant banana ball cat car dog duck elephant eagle fish fan"

lst = words.split()

dic = {}

for i in lst:
    first = i[0]

    if first not in dic:
        dic[first] = []

    dic[first].append(i)

print(dic)
'''

#38.Given a nested dictionary of students and marks, find the student with the highest average.

'''
students = {
    "Aman": {
        "Math": 80,
        "Python": 90,
        "SQL": 85
    },
    "Rahul": {
        "Math": 70,
        "Python": 88,
        "SQL": 75
    },
    "Arjun": {
        "Math": 95,
        "Python": 92,
        "SQL": 90
    },
    "Karan": {
        "Math": 78,
        "Python": 82,
        "SQL": 80
    }
}

h_avg = 0
h_name = ""


for i in students:
    marks = students[i]

    total = 0
    count = 0

    for j in marks:
        total += marks[j]
        count += 1

    avg = total/count

    if avg > h_avg:
        h_avg = avg
        h_name = i

print(h_avg, h_name)

'''


#39.Write a function to find the second-largest unique element in a list. 
'''
def sec_larg(lst):

    first = 0
    second = 0
    
    for i in lst:
        if i > first:
            second = first
            first = i
        elif i != first and i > second:
            second = i
    print(second)

lst = [10, 25, 40, 25, 50, 40, 30]

sec_larg(lst)

'''
'''
def sum_digit(num):
    if num == 0:
        return 0
    else:
        return(num % 10) + sum_digit(num // 10)


num = 12345

print(sum_digit(num))


print(12345//10)
'''
'''
lst = ["Batman", "Iron Man", "Thor"]

for index,i in enumerate(lst):
    print(index, i)
'''



keys = ["name", "age", "city"]
values = ["Aman", 22, "Bidar"]

var = dict(zip(keys,values))
    
print(var)


































































































































































































































                
        

























































































































































        



























































































































































































































        


































