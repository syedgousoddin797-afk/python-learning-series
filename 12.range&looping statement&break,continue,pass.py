 #Range()
'''
-> it is a class in python,when we use range()-> we are creating a range object

->Why/When?->when we need to have 'a sequence of NUMBERS'(counting,indexing,iteration)

*SYNTAX:-
1)range(stop)
2)range(start,stop)
3)range(start,stop,step)

->default value for start is = 0, #start in inclusive
->default value for step is =1
->NO default value for stop,      #stop is exclusive

*Features of range class
1)Immutable
2)earlier we use to have list[0,1,2,3,4,,,,,,,,,]->create all the numbers at once(consumes a lot of memory)
->Memory-Efficient of range-> it rememers how to generate them INSTEAD OF of creating all the numbers
3)indexing and slicing
4)can be used in Loops, Iterable
'''
'''
r1=range(5)      #1)creating a range object -> range(stop)
print(r1,id(r1))
print(type(r1))

r2=range(5,11)   #2)creating a range -> range(start,stop)
print(r2)

r3=range(15,25,2)#3)creating a range object -> range(start, stop, step)
print(r2)        #12 17 19 21 23

ln = list(r1)
print(ln)

print(list(range(0,11,2))) #[0, 2, 4, 6, 8, 10]

print(list(range(10, 1, -1)))

print(list(range(-1,-11,-1)))#sequence of negative numbers

print(list(range(-10,0,1)))#reverse sequence of number


#Looping statements
'''
'''
->when we need to execute a set of instruction/block of code repeatedly
until a condition is satisfied
->Avoid code Repatition
->can Automate Tepetitive Tasks
->works with collection


#1. for loop-->used for known number of iteration
#2. while loop-->used when we have unknown number of iteration a
                 condition is not satisfied.
#3.nested for loop-->
'''
'''
#1.for loop
#using for loop(reduce code repetition)

for value in range(1,6,1):
    print('hello') #OUTPUT:- hello->hello->hello->hello->hello->hello->

#use for loop and print me number from 1 to 5

for value in range(1,6,1):      
    print(value) #OUTPUT:- 1,2,3,4,5

print(list(range(1,6,1))) #creates no immdiately occupy memory

for value in range(1,6,1):#created on demand and hence memory efficient
    print(value)#1 2 3 4 5

#use for loop and range and print me numbers from -1 to -5

for n in range(-1,-6,-1):
    print(n)

print('++++++++++++++++++++++++++++++++++++++++++++++')
#range and collection works well with for loop
d={1:10,2:20,3:30,4:40,5:50}#sequence

#going through each element of a collection using loop
for ele in d.values(): #iteration /traversing the element of list
    print(ele) #10,20,30,40,50

s='python'
for c in s:
    print(c)
'''
print('=============================================================')



#3.while loop
#used when we need unknown no.of functions until the condition is True
'''
var = 1         #step1:-initialization
while var < 6:  #step2:-condition
    print('hello')
    var = var + 1#step3:-updation

#print numbers from 1 to 5 using while loop

i = 1
while i <= 5:
    print(i)
    i = i + 1

#print numbers from 10 to 5 using while loop

i = 10
while i >= 4: #when i is 4, this condition becomes false
    print(i) #10 9 8 7 6
    i = i - 1

#print numbers from -1 to -5 using while loop

n = -1
while n >= -5:
    print(n)
    n = n - 1
'''

#loop control statment
#1:Break-> used to stop the loop completely and exists from the loop
#       -> The lines of code present inside the loop body below the break statement won't execute
#       -> line so of code written outside the loop will execute after break normally
#       -> To Avoid unnecessary Iteration

#i. print number from 10 to 10 using for loop
'''
for i in range(1,11):
    print(i)
'''
#ii. print number from 1 to 10 using for loop ,but STOP/EXIT/BREAK the loop when if you encounter 7
'''
for i in range(1,11):
    if i == 7:
        break
    print(i, end=" ") #1 2 3 4 5 6 7 
'''

#iii. list of names and loop and print the names until u find with names starting with c

'''
names = ["Aman","Charlie","Rahul","Catherine","Neha","David","Chris","Priya","Cindy","Rohan","Emma","Caleb","Sophia","Aarav","Cameron"]
for ch in names:
    first = ch[0]
    if first == 'R': #if first.startwith('c'):
        break
    print(ch)
'''

#2.Continue->SKIPS the CURRENT iteration and moves to the next cycle of loop
#           ->it DOES NOT stop the loop
#           ->the below lines INSIDE the loop will be SKIPPED and jumps to next cycle of loop 
#           ->ignore unwanted cases

#i. program using continue
'''
for i in range(1,11):
    print(i)
    continue
    print('hello')
'''

#ii. WATP number for 1 to 10 but 5 to 7 sequence should not present
'''
for i in range(1, 11):
    if i == 5 or i == 7:
        continue
    print(i)
'''

#iii. have string 'Hello yello colour' and loop to print each character but SKIP letter 'l'
'''
st= 'Hello yello colour'
for i in st:
    if i == 'l':
        continue
    print(i)        
'''
'''
st= 'Hello yello colour'
for i in st:
    if i == 'l':
        continue
    print(i, end=' ') 
'''

#3. Pass-> does literally nothing when executed
#       -> used as a placeholder, when we have not written any code yet
#       -> any block/indentation cannot be left empty

for i in range(1,10):
    pass

print('outside the loop')


































