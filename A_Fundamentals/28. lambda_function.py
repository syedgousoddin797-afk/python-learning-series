#LAMBDA FUNCTION
'''
lambda function -> is a small, Anonymous Function defind using
lambda keyword

syntax -> lambda parameters: Expression

Rules
1)No function name
2)No return keyword
3)Only 1 Expression is Allowed
4)the Expression Result is Automatically returned in the form of only 1 object(any datatype)

Use of Lambda Function
1)lambda function exists to act as a simple helper function for a
  Higher Order function
2)when a function is used only once ,make it as a lambda function 
3)Code readablility /reduction

'''
'''
#1)call a lambda function, by assigning it to a variable
l=lambda a,b:a+b   #Defining a lambda function

#exp_result=l(30,40)
#print(exp_result)

print(l(40,50))

#2)lambda function Direct called

res=(lambda a,b:a+b)(90,50)
print(res)
print('++++++++++++++++++++++++++++++++++++++++')
print((lambda a,b:a*b)(90,50))
'''

#HOF -> a fucntion which takes another function as an input

#the lambda function,is used as a helper of HOF
'''
def square(n):
    return n**2

def cube(n):
    return n**3



#Approach 1:transform element of a collection 'WITHOUT using Lambda function'
def high_ord_fun(fun,collection): #manually defining HOF
    for ele in collection:#i am calling the cube function on each ele of collection
        print(fun(ele))#square(ele) #cube(ele)

l=[1,2,3]

high_ord_fun(square,l)
high_ord_fun(cube,l)


print('+++++++++++++++++++++++++++++++++++++++')

#Approach 1:transform element of a collection "USING Lambda function"
def high_ord_fun(fun,collection): #manually defining HOF
    for ele in collection:#i am calling the cube function on each ele of collection
        print(fun(ele))#square(ele) #cube(ele)

l=[1,2,3]

high_ord_fun(lambda v:v**2,l)
high_ord_fun(lambda v:v**3,l)
'''

'''
#----------------------------------SELF PRACTICES----------------------------


print((lambda a,b:a+b)(12,34))#addition
print((lambda a:a**2)(5))      #square
print((lambda a:a**3)(4))       #cube
print((lambda n: 'even' if n%2==0 else 'odd')(23)) #even and odd

print('-------------------------------------------------')

square = lambda x: x**2 #using loop in lambda function(square of number)
nums = [1,2,3,4,5]
for i in nums:
    print(square(i))


check = lambda x: 'even' if x%2==0 else 'odd'
for i in range(1,6):
    print(i,"->",check(i))


is_even = lambda x: x % 2 == 0
nums = [1, 2, 3, 4, 5, 6, 7, 8]
evens = []
for n in nums:
    if is_even(n):
        evens.append(n)
print(evens)   # [2, 4, 6, 8]

'''


res = lambda x: x%2==0
l = [1,2,3,4,5]

for i in l:
    if res(i):
        print(i)




















