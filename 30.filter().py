#FILTER (2nd HOF)
'''
filter(function,iterable)

    ->function->retruns True or False
    ->iteralbe->sequence

filters out elements from the iterable based on condition
and returns those elements only
->return filter object
'''
'''
l=[2,4,6,35,79,47,32,6,7,354]#iterable

def iseven(n): #this is the function to check even or not
    return n%2==0
''' 
'''
print(iseven(2))

def hof(fun,collection):

    newlist=[]

    for ele in collection:
        b=iseven(ele)
        newlist.append(b)

    return newlist

nl=hof(iseven,l)
print(nl)
'''

#f=filter(iseven,l)
#print(list(f))


#print( list( filter ( lambda n:n%2==0, l)))


#========================================================================
#| Level | Question |
#|---|---|
#| 🟢 Basic | 1. Filter all even numbers from a list. |
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even = list(filter(lambda x: x%2 == 0, numbers))
print(even)

#| 🟢 Basic | 2. Filter all odd numbers from a list. |
numbers2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
odd = tuple(filter(lambda x: x%2 == 1, numbers2))
print(odd)

#| 🟢 Basic | 3. Filter all positive numbers from a list. |
numbers3 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
positive = list(filter(lambda x: x>0, numbers3))
print(positive)

#| 🟢 Basic | 4. Filter all negative numbers from a list. |
numbers4 = [-1, 2, 3, -4, 5, -6, 7, 8, -9, -10]
negetive = set(filter(lambda x: x>0,numbers4))
print(negetive)
#| 🟢 Basic | 5. Filter numbers greater than 10. |
#| 🟡 Intermediate | 6. Filter all numbers divisible by 5. |
#| 🟡 Intermediate | 7. Filter all strings whose length is greater than 5. |
#| 🟡 Intermediate | 8. Filter all names starting with the letter `'A'`. |
#| 🟡 Intermediate | 9. Filter all empty strings from a list. |
#| 🟡 Intermediate | 10. Filter all numbers greater than the average of a list. |
#| 🔴 Advanced | 11. Filter all prime numbers from a list. |
#| 🔴 Advanced | 12. Filter all palindromic strings from a list. |
#| 🔴 Advanced | 13. Filter all numbers that are perfect squares. |
#| 🔴 Advanced | 14. Filter all strings containing only digits. |
#| 🔴 Advanced | 15. Filter duplicate values based on a condition. |


#=========================================================================
'''
from functools import reduce

numbers = [12, 45, 7, 89, 23]

maxi = reduce(lambda a,b:a if a>b else b,numbers)

print(maxi)
'''





















