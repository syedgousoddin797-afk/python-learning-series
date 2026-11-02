'''
print() -> inbuilt function in python is used to diaplay output
on the console or screen
->so that programmer see result of his code when executed

Note=>whatever u enter inside print(), python automatically
convert it to string(if needed) and shows it to screen

'''

#SYNTAX:- print(value)

print('sample message')

#SYNTAX->printing multiple items
        #print(v1,v2,v3,v4,v.......vn)

name='chetan'
subject='python'
institute='dcl'
city='bengaluru'

conc = name+" "+subject+" "+institute+" "+city
print(conc)

fs=f"{name} {subject} {institute} {city}"
print(fs)

print(name,subject,institute,city)#this is using multiple values

#there are 2 default arguments print(v1,v2,v3, sep=' ')

#1)print fuction using separator, sep
#it tell what should come between multiple values and bydefault it has whitespace
#if there are number values, sep is used n-1 times

print(19,11,2026)#print(29,12,2025, sep='customvalue')
print(29,12,2025, sep=' ')
print(29,12,2025, sep='/')
print(29,12,2025, sep='*')
print(29,12,2025, sep='%')
print('india->karnataka->bengaluru->yelahanka')
print('india','karnataka','bengaluru','yelahanka',sep='->')
print('--------------------------------------------------------')

#2)print function using end print(v1,v2,v3, end='\n')
#end tells what should come after printing all the value and default end='\n'
#after all the values are displayed, the end will be shown
'''
print('good',end='\n')
print('morning', end='\n')

print('good',end='')
print('morning', end='\n')
'''

print(10,20,30,40,end='\n')
print('hi',end='->')
print('bye')

print(10,20,30,40,sep='->',end='!\n')
print('i have printed using sep and end')


      

























