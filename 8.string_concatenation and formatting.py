#concatenation

'''
1.combining/joining 2 or more strings Together to make 1
  continuous string
2.we can concatenate strings using + operator

#SYNTAX:- string1+sting2+string3+.......
'''

'''
first_name='DENAERACY'
last_name='TARGYRAN'
full_name = first_name +' '+ last_name
print(full_name)


#int + str is not allow

Name = 'Trywin'
age = 23
marks = 99
height = 3.9

student = "student name is" + " " + Name + " " + "his age is" + " " + str(age) + " " + "he obtained marks" +" " + str(marks) + " " + "his height is" + " " +str(height)
print(student)
'''


#STRING FORMATTING
'''
Inserting variables or values into a string template in a clean, readable way,
without using + operator multiple times

#Three ways to achieve stringFormatting
1)using f-string (placeholder{})
2)using format() method
3)old % formatting
'''

#1)using f-strings
#SYNTAX:- f'string{variable_name}'
# * automatically converts type
# * easy to read
# * support expression inside {placeholder}
# * avoids using + multiple times

'''name='apex'
age = 23
s = f'students name is {name} and his age is {age}'
print(s)'''


#2)Using format method of string
#SYNTAX:- 'string with {} placeholders'.format(values)
'''
name = 'Triwin'
age = 23
marks = 99
height = 3.9

s3='student name is {} and age is {}'#var storing str
result = s3.format(name,age)#using the var calling format method -> returns the formatted string
print(result)

print('-----------------------------------------------------')
s4='student name is {} and age is {}'.format(name,age)
#format method returns the formatted string
print(s4)

s5='person name is {} and his age is {}'.format('aman',22)
#format method returns the formatted string
print(s5)
'''


#3) using old % formatting
#SYNTAX:- 'string %s %d' %f %(values)

s6 = 'human name is %s and age is %d and height is %f' %('Deepak',58,5.7)
print(s6)
























































