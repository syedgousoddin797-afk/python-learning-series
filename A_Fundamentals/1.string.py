#string is a collection of character, enclosed in a pair of single quoute
#or doulbe qoutes or triple quotes can be include uppercase, lowercase
#number,special character etc
#'''2''' doc string or document string

name='"Dracarys winter is coming with 1 year" Game of Thrones'
print(name)
print(type(name)) #str


#features of str
#1)str is Index based(positive and negative indexing)
nick='gigachad'
a=nick[-8:-1]
print(a)

#2)insertion order is maintained
print(nick)

#3)str is IMMUTABLE

print('------------------------------------')

#methods

sub='Python Is on Programming on Language'
#1.capitalize()
csp_sub=sub.capitalize()
print(csp_sub)

#2.title()
title_sub=sub.title()
print(title_sub)

#3.upper()
upper_sub=sub.upper()
print(upper_sub)

#4.isupper()
sub_isupper=sub.isupper()
print(sub_isupper)

#5.lower()
lower_sub=sub.lower()
print(lower_sub)

#6.islower()
islower_sub=sub.islower()
print(islower_sub)

#7.swapcase()
swap_case=sub.swapcase()
print(swap_case)

#8.startswith(substring)
starts_with=sub.startswith('Python Is Pro')
print(starts_with)

starts_with=sub.startswith('python is pro')
print(starts_with)

#9.endswith(substring)
ends_with=sub.endswith('anguage')
print(ends_with)

ends_with=sub.endswith('Anguage')
print(ends_with)

#10.count(substring)
count_s = sub.count('on')
print(count_s)

count_s = sub.count(' ')
print(count_s)

#11.index('substring')
ind_pos=sub.index('o')
print(ind_pos)

#12.isalpha()               #space also not be there because its a special character 
alpha_str = sub.isalpha()
print(alpha_str)


#13.isdecimal()
n='123333'
b6=n.isdecimal()
print(b6)

m='123333asdfsdf'
b7=m.isdecimal()
print(b7)

#14.isalnum()
j='123333asdfsdf'
b8=j.isalnum()
print(b8)

k='12333 3asdfsdf'
b9=k.isalnum()
print(b9)

#15.replace('existing_valve','new_value')
re_place = sub.replace('o','a')
print(re_place)

r_place = sub.replace('Python','Java')
print(r_place)

#16.lstrip()
s1='    saturday'
ns=s1.lstrip()
print(ns)

#17.rstrip()
s2='saturday     '
sn=s2.rstrip()
print(sn)

#18.strip()
s3='     Lazy_monday    '
ssn=s3.strip()
print(ssn)

#19.split() => returns me a list of word
word = sub.split()
print(word)
print(len(word))

#20. isDigit() 
number = '1234'
print(number.isDigit())

































































