#operator=> is a special symbol that performs an operation on varible and values(operands)
'''
Types of Operators
1.Arithmetic operators --> used to perform mathematical operations
2.Relational / comparision operators --> used to compare values (and result is Boolean)
3.Logical operators --> used to combining conditional statments (and result in boolean)
4.Bitwise operators -->
5.Assignment operators -->assign values to variables (sometimes it does along with operation)
6.Membership operators -->operators on the bits(binary digits) of intergers
7.Identity operators -->used to compare memory location/Address
'''

#1)arithmetic operators
'''
a=10
b=5
print(a+b)#add(sum).
print(a-b)#substraction(difference).
print(a*b)#multiplication(product).
print(a/b)#2.0 / true division gives Quotient where decimal value is shown
print(a//b)#floor divisiongives Quotient where, decimal value is NOT shown
print(a%b)#modulus gives th reminder
print(a**b)#Exponentiation i.e)power of.
'''


'''
1) take 2 numbers using input() and one should be used as a base and power
2)calculate the base raised to the power and store it in a varibale
3)use string formating and print-> basenumber raised to powernumber is result
                    Ex:10 rasied to 3 is 1000

a = int(input('number base: '))
b = int(input('number power: '))

result = a ** b
print(result)
'''

#2)Relational/Comparision operators
#realtional operator results in a boolean value
'''
a=10
b=10
print(a>b)
print(a>=b)#True
print(a<b)
print(a<=b)#True
print(a==b)#Equal to True
print(a!=b)#not equal False
'''

#3)Assignment operators =
'''
= ->simple assignment
+= -> add and assign
-= -> substract and assign
*= -> multiply and assign
/= -> divide and assign
//= -> flood division and assign
%= -> modulus and assing
'''
'''
c=30 #simple assigment
print(c)

c+=5 #c+=5 add and assignment
print(c)

c-=5 #substract and assign
print(c)

c*=5 #multiply and assign
print(c)

c/=5 #divide and assign
print(c)

c//=5 #flood division and assign
print(c)

c%=5 #modulus and assing
print(c)
'''



#4)Logical operator
#boolean_exp1 op boolean_exp2

#and gives true if both are True
d=10
e=4
res=d>e and d+1>e #True -> True
print(res)

print(e>d and d+1>e)#False and True --> False

print(d>e and e>d)#True and False -> False

print(e>d and e-1>d)#False and False -> False

#or gives true if atleast 1 is True
print(True or True)
print(True or False)
print(False or True)
print(False or False)

print('==========================================')

#negation ! notEqual

print(not True)
print(not False)

print('==========================================')

#5)Identity operators, is ,is not
#gives result in boolean

i1=10
i2=10
print(id(i1),id(i2))

res=i1 is i2
print(res)      #gives True if both obj have same memeory loaction

res2=i1 is not i2#gives False if both obj do not have same memeory loaction
print(res2)     #'is not' checks if both obj are NOT pointing to same location
 
print('================================================')

#6.Bitwise operator-> and &,  or |, not ~, xor ^, left shift<<, right shift >>
#Bitwise operators are used to compare (binary) numbers

a=12
b=5
res=a&b
print(res)#4

print(a|b)#13

print(a^b)#9

print(~a)#-13

print(a<<2)#48

print(a>>2)#3

print(bin(5))#function which returns the bits for correponding

