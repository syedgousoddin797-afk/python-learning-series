#list
#empty list

a=[] #one way of creating empty list

print(a) #default value is []
dt=type(a)
print(dt)

num_a=len(a) #returns the no of elements in list
print(num_a)  

print("======================================")

b=list() #second way of creating empty list

print(b) #default value is []
dt2=type(b)
print(dt2)
num_b=len(b)#returns the no of elements in list
print(num_b)


print("======================================")

#list with elements
c=[10,20,30,40.6,False,7-8j,10,20]#it is a homogenous and heterogenous
print(c) #insertion order is maintained
         #list allows duplicates

print("======================================")

d=[91,98,45]

#if i want to access the 1st value ,index?

#access using index position->variable[index]

print(d[0])#positive indexing
print(d[-1])#negative indexing

print("======================================")

#modify a value in list->var_name[index]=new_value

D=[50, 60, 54, 63]

D[2]=420
print(D)

print('===========================================')

#METHODS

l = [10, 20, 30, 40, 20, 50, 60, 20]
#1.append()
append = l.append(13)   #its used to add the only one item at end

#2.extend()
extend = l.extend([00, 00]) #its used add the list or multiple items at the end

#3.insert()
insert = l.insert(1,58)#its used to insert the item at specific index position

#4.remove()
remove = l.remove(50)#its used to remove the specific item

#5.pop()
pop = l.pop(3) #its used to delete the item from list using index positin or by default last item

#6.clear() --> it is used to delete each item of list

#7.index()
index = l.index(20) #its used to return the index number of given value
print(index)

#8.count()          #its used to count the specific item how many time repeated
count = l.count(20)
print(count)

#9.sort() #its used to make a list is ascending order
sort = l.sort()
print(sort)

#10.reverse() #its used to reverse the list
reverse = l.reverse()
print(reverse)

print(l)

#=================================================================================================================

# Difference Between List and Tuple
#
# Feature          List                  Tuple
# ------------------------------------------------
# Syntax           []                    ()
# Mutability       Mutable                Immutable
# Modification     Can modify            Cannot modify
# Add elements     append()               Not directly possible
# Remove elements  remove()               Not directly possible
# Performance      Comparatively slower   Comparatively faster
# Memory           More memory            Less memory
# Methods          More methods           Fewer methods
#
# List Example:
# fruits = ["Apple", "Banana", "Mango"]
#
# Tuple Example:
# fruits = ("Apple", "Banana", "Mango")
#
# List is used when data needs to be modified.
# Tuple is used when data should remain fixed.





































