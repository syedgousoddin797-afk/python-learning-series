#DCS
'''
statemets used to control the flow of Execution of program based on certain condition
1)if
2)if else
3)if-elif-else ladder
4)nested if

Indentation->means providing spaces at the beginning of a line
    -> in python identation is used to define a BLOCK of code
    -> used for specifying if block, else block etc,, if not followed it gives error
'''

#1)simple if
'''
n=int(input('enter a number:'))
if n>0:
    print(f'{n} is a positive number')
    print('happy new year 2026')
print('end')


n=int(input('enter a number:'))
if (n>0):
    print(f'{n} is a positive number')
if (n>10):
    print(f'{n} is a poitive number')
if (n>20):
    print(f'{n} is a poitive number')
'''

#2)else-if
#->if block executes when condition is true and else block execute when condition is False
#->this is used when we have exactly possibility/options/choice
#->else is NOT having any condition
'''
age=int(input('enter age of a person:'))

if age>18:
    print(f'person age is {age}, hence an adult')
else:
    print(f'person age is {age}, hence an minor')

marks=int(input('enter marks of a student'))

if marks>=35:
    print(f'students marks is {marks}, PASSED')
else:
    print('Failed')
'''

#3)if-elif-else
#-> it is used when we have multiple conditions to check
#->The 1st matching condition and its corresponding block is executed
#->we can have any no of elif blocks
#->but we can have only 1 else block and it should at the last
#else is optional
'''
marks = 80
if marks>=85 and marks<=100:
    print('A grade')
elif marks>=65 and marks<=84:
    print('B grade')
elif marks>=45 and marks<=64:
    print('C grade')
elif marks>=35 and marks<=44:
    print('D grade')
else:
    print('Failed')
'''

#4)Having 1 if block inside another 1 block
#->used to check multiple levels of condition
#or
#->To test one condition inside another condition

'''
take userinput of marks
using nestedif -->
if marks >=40
        ->greater than 70 -> print('distinction')
        ->prnt('1st class')
else:
    print('failed')
'''
'''
marks=int(input('enter marks:'))
if marks>=40:                    #outer if condition

    if marks>=75:                #inner if condition
        print('Distinction')     #inner if block
    else:                        #inner else block
        print('Average')
elif marks>=0 and marks<=40:      #outer elif condition
    if marks>=30:                 #inner if cond
        print('eligible re-exam') #inner if block    
    else:                         #inner else block
        print('failed')
else:                             #outer else
    print('invalid marks entered')#outer else block
'''


#5.conditional expression/Ternary operator
#short hand way of representing if-else in one line
#SYNTAX:- TRUE-EXP IF CONDITION1 ELSE FALSE-EXP
'''
age = 19
result='Adult' if age>=18 else 'Minor' 
print(result)

print('==================================================')

number=int(input('enter number'))

#o='positive' if number>0 else 'negative'
#eo='even' if number%2==0 else 'odd'
#print(eo)

st='Thor'
result = st.upper() if len(st)<=5 else st.lower()
print(result)
'''



