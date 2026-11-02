#COMPREHENSION

'''
comprehension are a compact readable one line way to create
new collection, from another iterable

3 type
1)list comprehension
2)set comprehesion
3)dict comprehension
'''

l=[4,7,23,9,22]
#1)List comprehesion

#1)l=[expression for variable in collection] #this is a syntax for TRANSFORMING each element

sql=[ele**2 for ele in l]
print(sql)


#1.2)l=[expression for variable in collection if condition] #for FILTERING each element using condition

fl=[ele**2 for ele in l if ele%2==0]#square only even number
print(fl)

#1.3)l=[true_exp if condition else false_exp for variable in collection]
t1 = [ele**2 if ele%2==0 else ele**3 for ele in l]
print(t1)

# Q1. Given a list of numbers, create a new list containing the squares of all numbers using list comprehension.

numbers = [1, 2, 3, 4, 5]
# Expected output: [1, 4, 9, 16, 25]

res = [i**2 for i in numbers]
print(res)
