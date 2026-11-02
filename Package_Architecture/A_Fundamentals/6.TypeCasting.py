#TypeCasting: Process of converting 1 datatype to another type of data
#why we use it :-
#1. To format data
#2. To match the type for performing operations
#3. To store data into a different type

                #i. Implicit Typecasting [automatic/python]
#typeCasting
                #ii. Explicit Typecasting [Manual/programmer]


'''
single value types

'''
#bool --> int --> float --> complex

a = True + True
print(a)

b = 1 + True
print(b)                    #bool to int

c = 1.1 + True
print(c)                    #bool to float

d = 12 + 12j + True
print(d)                    #bool to complex

bol = True

a = int(bol)
print(a)

b = float(bol)
print(b)

c = complex(bol)
print(c)


print('------------------------------------------------------------------------------')


#int --> float --> complex --> bool

A = 1 + 1.1
print(A)                    #float to int

B = 1 + 2j + 3
print(B)                    #complex to int
 
C = 3 + True
print(C)                    #bool to int

i = 1

a = float(i)
print(a)
b = complex(i)
print(b)
c = bool(i)
print(c)

print('--------------------------------------------------------------------------')

#float --> complex --> bool --> int

first = 2.1 + 2.2 + 3j
print(first)                #complex to float

second = 2.3 + True
print(second)               #bool to float

third = 2.5 + 3
print(third)                #int to float

f = 2.2
a = int(f)
print(a)
b = complex(f)
print(b)
c = bool(f)
print(c)


print('------------------------------------------------------------------------')

#complex --> bool --> int --> float

i = True + 1 + 1j
print(i)                    #bool to complex

ii = 12 + 12 +12j
print(ii)                   #int to complex

iii = 12.2 + 22.3 + 23.2j
print(iii)                  #float to complex

com = 1+2j

#a = int(com)  #error
#print(a)

#b = float(com)
#print(b)      #error

c = bool(com)
print(c)       #this work


print('------------------------------------------------------------------------')


#Multi-value datatype

#1.LIST --> [TUPLE, SET, STRING]

#2.TUPLE --> (LIST, SET, STRING)

#3.SET --> {LIST, TUPLE, STRING}

#4.STR --> (LIST, TUPLE, SET)

#5.DICT --> {LIST, TUPLE, SET, STRING}

student = {
    "name": "Aman",
    "age": 22,
    "city": "Bidar",
    "course": "BE CSE",
    "college": "VTU",
    "semester": 8,
    "cgpa": 8.5,
    "phone": "9876543210",
    "email": "aman@gmail.com",
    "status": "Graduate"
}

sstudent = set(student)
print(sstudent)


#Inbuilt function

#chr(integer) --> converts ucp into character and return that character

#ASSCI VALUE

c1 = chr(65)
print(c1) #A

c2 = chr(90)
print(c2) #Z

c3 = chr(97)
print(c3) #a

c4 = chr(122)
print(c4) #z

c5 = chr(32)
print(c5) #space


#ord() --> converts character into integer and returns the interger

i1 = ord('A')#65
print(i1)

i2 = ord('Z')#90
print(i2)

i3 = ord('a')#97
print(i3)

i4 = ord('z')#122
print(i4)

i5 = ord('❤')
print(i5)#10084

#------------------------------------------------------------------------------------

#input()
#inbuilt function used to take input from the user(keyboard)
#whatever the user enters, will be taken in form of string (str type)

#SYNTAX:-
        # VAR = INPUT('ENTER VALUE:')

#name = input("Enter your name:")
#print(name)


#explicit typecasting from str to int

#first_val = int(input("enter the first number:"))
#second_val = int(input("enter the second number:"))
#total = first_val + second_val
#print(total)

















































