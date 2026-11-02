'''
#eval()
1.eval function is an inuilt function that 'eval'uates)executes)
  a string as a python EXPRESSION and it returns result AND it can also AUTO-DECIDES the
  datatype of the result returned after evaluating.

2. python expression  is combination of values, variable, operators and functions
   that results in a SINGLE VALUE when evaluated/calculation
'''

#SYNTAX:-
        #var_name=eval('valid python expression')

#n1 = int(input('enter a name:'))
#print(type(n1))

print('_________________________________')

a = eval(input('Enter the string:'))
print(type(a))

b = eval(input('Enter the interger:'))
print(type(b))

c = eval(input('Enter the float:'))
print(type(c))

d = eval(input('Enter the bool:'))
print(type(d))

e = eval(input('Enter the complex:'))
print(type(e))

l = eval(input('Enter the list:'))
print(type(l))

t = eval(input('Enter the tuple:'))
print(type(t))

st = eval(input('Enter the set:'))
print(type(st))

dct = eval(input('Enter the dictionary:'))
print(type(dct))
