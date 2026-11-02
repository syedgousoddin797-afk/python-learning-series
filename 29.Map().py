#predefined HOF
#1)map()
#2)filter()
'''

syntax->
        map(function,iterable)

        -> function -> shud take 1 argument
        -> iterable-> sequence

-> Applies a given function to each element in an iterable
-> Returns a map object( an interator)
'''
'''
def double(n):
    return n*2

print(double(10))
'''
#print((lambda n:n**2)(10)) #using lambda function
'''
def cube(n):
    return n**3
'''
print('-------------------------------------------')
'''
def higher_ord_fun(fun, collection): #manually defining HOF
    new_list=[] #new empty list
    for ele in collection:#i am calling the cube function on each element of collection
        d = fun(ele)
        new_list.append(d)#after doubling the value append to new list
    return new_list
'''
#l=[2,3,4]
'''
doubled_list=higher_ord_fun(double,l)
print(doubled_list)#[4,6,8]

doubled_list=higher_ord_fun(lambda n:n*2,l)
print(doubled_list)#[4,6,8]

print('---------------')

m=map(double,l)
print(list(m))
'''
print('+++++++++++++++++++')
'''
print(list(map(lambda n:n*2,[2,3,4])))

print(list(map(lambda a:a**3, [10,20,30])))

#map() does transformation and returns a new iterable

print(list(map(lambda n:fact*n,5)))
'''
'''
l=['aman apex']
y=lambda i:i.split()
print(list(map(y,l)))
'''

#| No. | Question 

#| 1 | Find the square of every number using `map()`. |
l = [1,2,3,4,5,6]
sq = list(map(lambda x: x**2,l))
print(sq)

#| 2 | Find the cube of every number using `map()`. |
l = [1,2,3,4,5,6]
cube = list(map(lambda x: x**3,l))
print(cube)

#| 3 | Convert a list of strings into integers. |
st = "1 2 3 4 5 6 7 8 9 10"
integer = list(map(int,st.split()))
print(integer)

#| 4 | Convert all strings in a list to uppercase. |
st2 = ["Convert", "all", "strings", "in", "a", "list", "to" "uppercase"]
cap = list(map(lambda x:x.upper(),st2))
print(cap)

#| 5 | Add corresponding elements of two lists using `map()`. |
#| 6 | Convert a list of Celsius temperatures into Fahrenheit. |
#| 7 | Find the length of every string in a list. |
#| 8 | Convert a list of integers into strings. |
#| 9 | Calculate the square root of every number using `map()`. |
#| 10 | Compare `map()` and list comprehension with examples. |

































